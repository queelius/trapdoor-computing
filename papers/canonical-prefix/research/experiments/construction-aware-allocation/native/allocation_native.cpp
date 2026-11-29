// New finite-study facade and bounded builder. The historical evaluator is unchanged.
#include <algorithm>
#include <array>
#include <bit>
#include <cstddef>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
#include <chrono>
#include <filesystem>
#include "../snapshots/hash.hpp"
#include "../snapshots/hash_map.hpp"

namespace study {
constexpr unsigned bank_size = 256, queries = 4096, query_start = 1024, cap = 128;
constexpr uint64_t fnv_offset = 14695981039346656037ULL;
using Bits = std::array<uint64_t, queries / 64>;

std::string big_bytes(uint64_t x) {
    std::string result(8, '\0');
    for (int j = 7; j >= 0; --j) { result[j] = static_cast<char>(x & 255); x >>= 8; }
    return result;
}
struct Hash {
    using hash_type = uint64_t;
    unsigned mode;
    uint64_t operator()(uint64_t key) const {
        return lapidary::phf_hash_with_seed(big_bytes(key), fnv_offset);
    }
    uint64_t mix(uint64_t base, size_t seed) const {
        const auto mixed = lapidary::phf_hash_with_seed(big_bytes(base), seed);
        return (mode == 1 && (mixed & 256)) ? (mixed & 127) : (mixed & 255);
    }
};
struct Identity {
    using value_type = uint64_t;
    uint64_t operator()(uint64_t x) const { return x; }
};
using Evaluator = bernoulli::hash_map<Hash, Identity>;
std::array<uint64_t, bank_size> seeds() {
    std::array<uint64_t, bank_size> result{};
    for (unsigned j = 0; j < bank_size; ++j)
        result[j] = lapidary::phf_remix(0x9e3779b97f4a7c15ULL * (j + 1));
    return result;
}
void check(unsigned mode, unsigned e, unsigned k) {
    if (mode > 1 || k < 1 || k >= e || e > 256) throw std::runtime_error("unsupported mode/range");
}
int decode(uint64_t raw, unsigned k, unsigned e) {
    return raw < k ? 0 : (raw < e ? 1 : 2);
}
std::string artifact(unsigned mode, unsigned e, unsigned k, uint64_t seed) {
    std::array<unsigned, 16> b{1, 8, mode, 0, e >> 8, e & 255, k >> 8, k & 255};
    for (unsigned j = 0; j < 8; ++j) b[j+8] = (seed >> ((7-j)*8)) & 255;
    std::ostringstream s;
    for (auto byte : b) s << std::hex << std::setw(2) << std::setfill('0') << byte;
    return s.str();
}
void put16(std::ostream& out, unsigned x) {
    out.put(static_cast<char>(x & 255)); out.put(static_cast<char>(x >> 8));
}
std::ofstream checked_output(const std::filesystem::path& path, bool binary = false) {
    std::ofstream output(path, std::ios::out | (binary ? std::ios::binary : std::ios::openmode{}));
    output.exceptions(std::ios::failbit | std::ios::badbit);
    return output;
}
unsigned get8(std::istream& in) {
    const int value = in.get();
    if (value == std::char_traits<char>::eof()) throw std::runtime_error("truncated binary request");
    return static_cast<unsigned>(value);
}
unsigned get16(std::istream& in) { unsigned hi = get8(in); return hi*256 + get8(in); }
template <class T> void array_json(std::ostream& out, const T& xs) {
    out << '['; bool comma = false;
    for (auto x : xs) { if (comma) out << ','; comma = true; out << x; }
    out << ']';
}

void bank(const std::filesystem::path& output, unsigned mode, unsigned n0, unsigned n1) {
    check(mode, 256, 128);
    if (!n0 || !n1 || n0+n1 > query_start) throw std::runtime_error("invalid training counts");
    std::filesystem::create_directories(output);
    const auto bank_seeds = seeds();
    const unsigned n = n0+n1;
    std::vector<std::vector<uint16_t>> raw(bank_size, std::vector<uint16_t>(n+queries));
    std::array<uint64_t, 256> query_hist{};
    auto matrix = checked_output(output/"raw-matrix.u16le", true);
    auto pair_file = checked_output(output/"ordered-pair-diagonals.u16le", true);
    auto summary = checked_output(output/"allocations.jsonl");
    auto work = checked_output(output/"native-work.json");
    for (unsigned j = 0; j < bank_size; ++j) {
        Evaluator eval(Hash{mode}, Identity{}, bank_seeds[j], 0.0);
        for (unsigned i = 0; i < n+queries; ++i) {
            const uint64_t key = i < n ? i : query_start+i-n;
            raw[j][i] = static_cast<uint16_t>(eval(key));
            put16(matrix, raw[j][i]);
            if (i >= n) ++query_hist[raw[j][i]];
        }
    }
    matrix.close();
    uint64_t offset = 0, pair_count_total = 0, predicates = 0, training_predicates = 0;
    for (unsigned k = 1; k < 256; ++k) {
        std::vector<unsigned> successful;
        for (unsigned j = 0; j < bank_size; ++j) {
            bool correct = true;
            for (unsigned i = 0; i < n; ++i) {
                ++training_predicates;
                if ((raw[j][i] < k ? 0U : 1U) != (i < n0 ? 0U : 1U)) { correct = false; break; }
            }
            if (correct) successful.push_back(j);
        }
        std::vector<Bits> zero(successful.size());
        std::vector<unsigned> zero_counts(successful.size());
        uint64_t sum_zero = 0;
        for (size_t a = 0; a < successful.size(); ++a) {
            for (unsigned x = 0; x < queries; ++x) {
                if (raw[successful[a]][n+x] < k) { zero[a][x/64] |= uint64_t{1} << (x%64); ++zero_counts[a]; }
            }
            sum_zero += zero_counts[a];
        }
        std::array<uint64_t,4> counts{};
        std::array<uint64_t,2> sum_min{};
        for (size_t a = 0; a < successful.size(); ++a) {
            for (size_t b = 0; b < successful.size(); ++b) {
                unsigned n00 = 0;
                for (unsigned w = 0; w < queries/64; ++w) n00 += std::popcount(zero[a][w] & zero[b][w]);
                unsigned n01 = zero_counts[a]-n00, n10 = zero_counts[b]-n00;
                unsigned n11 = queries-n00-n01-n10;
                put16(pair_file, n00); put16(pair_file, n11);
                counts[0] += n00; counts[1] += n01; counts[2] += n10; counts[3] += n11;
                for (unsigned r = 2; r <= 3; ++r)
                    sum_min[r-2] += std::min(r*queries,4*n00) + std::min((4-r)*queries,4*n11);
            }
        }
        uint64_t unconditioned_zero = 0;
        for (unsigned v = 0; v < k; ++v) unconditioned_zero += query_hist[v];
        const uint64_t pairs = successful.size()*successful.size();
        summary << "{\"k\":" << k << ",\"successful_indices\":";
        array_json(summary,successful);
        summary << ",\"pair_count\":" << pairs << ",\"pair_byte_offset\":" << offset
                << ",\"sum_counts\":"; array_json(summary,counts);
        summary << ",\"sum_min_r2\":" << sum_min[0] << ",\"sum_min_r3\":" << sum_min[1]
                << ",\"successful_query_zero\":" << sum_zero
                << ",\"unconditioned_query_zero\":" << unconditioned_zero << "}\n";
        offset += 4*pairs; pair_count_total += pairs; predicates += successful.size()*queries;
    }
    work << "{\"bank_raw_evaluations\":" << bank_size*(n+queries)
         << ",\"bank_hash_primitive_calls\":" << 2*bank_size*(n+queries)
         << ",\"bank_training_raw_evaluations\":" << bank_size*n
         << ",\"bank_training_hash_primitive_calls\":" << 2*bank_size*n
         << ",\"bank_query_raw_evaluations\":" << bank_size*queries
         << ",\"bank_query_hash_primitive_calls\":" << 2*bank_size*queries
         << ",\"training_cut_predicates_upper_bound\":" << 255*bank_size*n
         << ",\"training_cut_predicates\":" << training_predicates
         << ",\"oracle_query_predicates\":" << predicates
         << ",\"ordered_pairs\":" << pair_count_total
         << ",\"pair_popcounts\":" << pair_count_total*(queries/64) << "}\n";
    pair_file.close(); summary.close(); work.close();
}

struct Build {
    bool success = false;
    unsigned attempts = 0, selected = 0;
    uint64_t training_calls = 0, verification_calls = 0, query_calls = 0;
    double training_seconds = 0, verification_seconds = 0;
};
Build construct(unsigned mode, unsigned e, unsigned k, unsigned n0, unsigned n1,
                const std::array<unsigned,cap>& draws) {
    Build result;
    const auto start = std::chrono::steady_clock::now();
    const auto bank_seeds = seeds();
    for (auto j : draws) {
        ++result.attempts;
        Evaluator eval(Hash{mode}, Identity{}, bank_seeds[j], 0.0);
        bool correct = true;
        for (unsigned x = 0; x < n0+n1; ++x) {
            ++result.training_calls;
            if (decode(eval(uint64_t{x}), k, e) != (x < n0 ? 0 : 1)) { correct = false; break; }
        }
        if (correct) {
            result.success = true; result.selected = j;
            const auto verified_start = std::chrono::steady_clock::now();
            result.training_seconds = std::chrono::duration<double>(verified_start-start).count();
            // Charge independent verification, do not reuse candidate results.
            for (unsigned x = 0; x < n0+n1; ++x) {
                ++result.verification_calls;
                if (decode(eval(uint64_t{x}), k, e) != (x < n0 ? 0 : 1))
                    throw std::runtime_error("member verification failed");
            }
            result.verification_seconds = std::chrono::duration<double>(std::chrono::steady_clock::now()-verified_start).count();
            break;
        }
    }
    if (!result.success) result.training_seconds = std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    return result;
}
void build_json(std::ostream& out, const Build& b, unsigned mode, unsigned e, unsigned k) {
    out << "{\"success\":" << (b.success ? "true" : "false") << ",\"attempts\":" << b.attempts
        << ",\"training_calls\":" << b.training_calls << ",\"verification_calls\":" << b.verification_calls
        << ",\"query_calls\":" << b.query_calls << ",\"hash_primitive_calls\":"
        << 2*(b.training_calls+b.verification_calls+b.query_calls)
        << ",\"artifact_bytes\":" << (b.success ? 16 : 0) << ",\"selected_index\":";
    if (b.success) out << b.selected; else out << "null";
    out << ",\"artifact\":";
    if (b.success) out << '"' << artifact(mode,e,k,seeds()[b.selected]) << '"'; else out << "null";
    out << '}';
}
void measured(const std::filesystem::path& request, const std::filesystem::path& timing_path = {}) {
    std::ifstream in(request,std::ios::binary);
    std::ofstream timings;
    if (!timing_path.empty()) timings = checked_output(timing_path);
    unsigned mode = get8(in), e = get16(in), k = get16(in);
    unsigned n0 = get16(in), n1 = get16(in), pairs = get16(in);
    check(mode,e,k);
    if (!n0 || !n1 || n0+n1 > query_start || !pairs) throw std::runtime_error("invalid request counts");
    for (unsigned pair = 0; pair < pairs; ++pair) {
        std::array<unsigned,cap> first_draws{},second_draws{};
        for (auto& x : first_draws) x = get8(in);
        for (auto& x : second_draws) x = get8(in);
        auto first = construct(mode,e,k,n0,n1,first_draws);
        auto second = construct(mode,e,k,n0,n1,second_draws);
        const unsigned labels = e == 256 ? 2 : 3;
        std::vector<uint64_t> joint(labels*labels), shared(labels*labels);
        auto query_start_time = std::chrono::steady_clock::now();
        if (first.success) {
            Evaluator eval(Hash{mode},Identity{},seeds()[first.selected],0.0);
            for (unsigned x = query_start; x < query_start+queries; ++x) {
                auto y = decode(eval(uint64_t{x}),k,e);
                ++shared[y*labels+y];
            }
        }
        const auto shared_seconds = std::chrono::duration<double>(std::chrono::steady_clock::now()-query_start_time).count();
        query_start_time = std::chrono::steady_clock::now();
        if (first.success && second.success) {
            Evaluator a(Hash{mode},Identity{},seeds()[first.selected],0.0);
            Evaluator b(Hash{mode},Identity{},seeds()[second.selected],0.0);
            for (unsigned x = query_start; x < query_start+queries; ++x) {
                ++joint[decode(a(uint64_t{x}),k,e)*labels+decode(b(uint64_t{x}),k,e)];
            }
            first.query_calls = queries; second.query_calls = queries;
        }
        const auto joint_seconds = std::chrono::duration<double>(std::chrono::steady_clock::now()-query_start_time).count();
        if (timings.is_open()) {
            timings << "{\"pair_index\":" << pair
                    << ",\"first_training_seconds\":" << first.training_seconds
                    << ",\"first_verification_seconds\":" << first.verification_seconds
                    << ",\"second_training_seconds\":" << second.training_seconds
                    << ",\"second_verification_seconds\":" << second.verification_seconds
                    << ",\"joint_lookup_seconds\":" << joint_seconds
                    << ",\"shared_control_lookup_seconds\":" << shared_seconds << "}\n";
        }
        std::cout << "{\"pair_index\":" << pair << ",\"first\":";
        build_json(std::cout,first,mode,e,k);
        std::cout << ",\"second\":"; build_json(std::cout,second,mode,e,k);
        std::cout << ",\"joint_counts\":";
        if (first.success && second.success) array_json(std::cout,joint); else std::cout << "null";
        std::cout << ",\"shared_counts\":";
        if (first.success) array_json(std::cout,shared); else std::cout << "null";
        std::cout << ",\"shared_control_query_calls\":" << (first.success ? queries : 0) << "}\n";
    }
    if (in.peek() != std::char_traits<char>::eof()) throw std::runtime_error("trailing request bytes");
    if (timings.is_open()) timings.close();
}
} // namespace study

int main(int argc,char** argv) {
    try {
        if (argc >= 2 && std::string(argv[1]) == "probe" && argc == 7) {
            const uint64_t key = std::stoull(argv[2]), seed = std::stoull(argv[3]);
            const unsigned mode = std::stoul(argv[4]), e = std::stoul(argv[5]), k = std::stoul(argv[6]);
            study::check(mode,e,k);
            study::Evaluator eval(study::Hash{mode},study::Identity{},seed,0.0);
            auto raw = eval(key); auto y = study::decode(raw,k,e);
            std::cout << "{\"raw\":" << raw << ",\"decoded\":";
            if (y == 2) std::cout << "null"; else std::cout << y;
            std::cout << ",\"artifact\":\"" << study::artifact(mode,e,k,seed) << "\"}\n";
        } else if (argc == 6 && std::string(argv[1]) == "bank") {
            study::bank(argv[2],std::stoul(argv[3]),std::stoul(argv[4]),std::stoul(argv[5]));
        } else if ((argc == 3 || argc == 4) && std::string(argv[1]) == "build") {
            study::measured(argv[2],argc == 4 ? argv[3] : "");
        } else throw std::runtime_error("usage: probe KEY SEED MODE E K | bank DIR MODE N0 N1 | build REQUEST");
        std::cout.flush();
        if (!std::cout) throw std::runtime_error("failed scientific output stream");
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n'; return 2;
    }
}

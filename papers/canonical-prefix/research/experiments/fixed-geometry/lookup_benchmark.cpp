// Post-seal benchmark: actual public native lookup plus exact aggregation.
#include <lapidary/retrieval/ribbon_retrieval.hpp>
#include <chrono>
#include <iostream>
#include <map>
#include <stdexcept>

uint64_t read64() {
    uint64_t value = 0;
    for (int index = 0; index < 8; ++index) {
        const int byte = std::cin.get();
        if (byte < 0) {
            throw std::runtime_error("truncated input");
        }
        value = (value << 8) | uint64_t(byte);
    }
    return value;
}

void write64(uint64_t value) {
    for (int index = 7; index >= 0; --index) {
        std::cout.put(char(value >> (8 * index)));
    }
}

std::string blob() {
    const auto size = read64();
    if (size > (1 << 24)) {
        throw std::runtime_error("oversized blob");
    }
    std::string result(size, '\0');
    std::cin.read(result.data(), size);
    if (!std::cin) {
        throw std::runtime_error("truncated blob");
    }
    return result;
}

int main() {
    try {
        char magic[4]{};
        std::cin.read(magic, 4);
        if (std::string(magic, 4) != "FGB1") {
            throw std::runtime_error("invalid protocol");
        }
        const auto raw = blob();
        std::vector<std::byte> bytes(raw.size());
        std::memcpy(bytes.data(), raw.data(), raw.size());
        lapidary::phf_serial::reader reader(bytes);
        uint32_t width;
        uint64_t seed, rows, members, words;
        if (!reader.read(width) || !reader.read(seed) || !reader.read(rows)
            || !reader.read(members) || !reader.read(words) || width != 32
            || rows < 64 || rows > 1000000 || members == 0 || members > rows
            || words != rows || reader.remaining() != 4 * words) {
            throw std::runtime_error("invalid artifact layout");
        }
        const auto native = lapidary::ribbon_retrieval<32>::deserialize(bytes);
        if (!native) {
            throw std::runtime_error("invalid native artifact");
        }
        const auto repeats = read64();
        const auto count = read64();
        if (repeats < 1 || repeats > 3 || count < 1 || count > 1000000) {
            throw std::runtime_error("invalid benchmark budget");
        }
        std::vector<std::string> queries;
        queries.reserve(count);
        for (uint64_t index = 0; index < count; ++index) {
            queries.push_back(blob());
        }
        if (std::cin.peek() != EOF) {
            throw std::runtime_error("trailing input");
        }
        std::vector<uint64_t> nanoseconds;
        std::map<uint32_t, uint64_t> reference;
        for (uint64_t repeat = 0; repeat < repeats; ++repeat) {
            const auto begin = std::chrono::steady_clock::now();
            std::map<uint32_t, uint64_t> counts;
            for (const auto& query : queries) {
                ++counts[native->lookup(query)];
            }
            const auto end = std::chrono::steady_clock::now();
            nanoseconds.push_back(std::chrono::duration_cast<std::chrono::nanoseconds>(end - begin).count());
            if (repeat == 0) {
                reference = std::move(counts);
            } else if (counts != reference) {
                throw std::runtime_error("nonrepeatable native lookup");
            }
        }
        std::cout.write("FGB1", 4);
        write64(nanoseconds.size());
        for (const auto elapsed : nanoseconds) {
            write64(elapsed);
        }
        write64(reference.size());
        for (const auto [value, count] : reference) {
            write64(value);
            write64(count);
        }
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

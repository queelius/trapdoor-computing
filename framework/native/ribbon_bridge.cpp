// Bridge to actual lapidary ribbon_retrieval<32> at be92fa6f1ea982f0758851e830e3a9aee94ee357.
// Wire: TFR1 + BE u64 counts/blob lengths; output words BE u32.
// Build: count, (key blob, value blob)* -> native serialization blob.
// Apply: native serialization blob, count, key blobs -> count, value blobs.
#include <lapidary/retrieval/ribbon_retrieval.hpp>
#include <array>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_set>

namespace {
using Ribbon = lapidary::ribbon_retrieval<32>;
class Reader {
    std::string_view data_;
    size_t offset_ = 0;
public:
    explicit Reader(std::string_view data) : data_(data) {}
    size_t remaining() const { return data_.size() - offset_; }
    std::string_view take(size_t size) {
        if (size > remaining()) throw std::runtime_error("truncated request");
        auto value = data_.substr(offset_, size);
        offset_ += size;
        return value;
    }
    uint64_t number() {
        uint64_t result = 0;
        for (unsigned char byte : take(8)) result = (result << 8) | byte;
        return result;
    }
    std::string_view blob() {
        auto size = number();
        if (size > remaining()) throw std::runtime_error("invalid blob length");
        return take(static_cast<size_t>(size));
    }
    void finish() const {
        if (remaining()) throw std::runtime_error("trailing request data");
    }
};
void number(std::string& out, uint64_t value) {
    for (int shift = 56; shift >= 0; shift -= 8) out.push_back(static_cast<char>(value >> shift));
}
void blob(std::string& out, std::string_view value) {
    number(out, value.size());
    out.append(value);
}
uint32_t value_of(std::string_view word) {
    if (word.size() != 4) throw std::runtime_error("output word must be four bytes");
    uint32_t value = 0;
    for (unsigned char byte : word) value = (value << 8) | byte;
    return value;
}
std::string word_of(uint32_t value) {
    std::string word;
    for (int shift = 24; shift >= 0; shift -= 8) word.push_back(static_cast<char>(value >> shift));
    return word;
}
Ribbon checked_artifact(std::string_view serialized) {
    // Upstream deserialize omits solution/row consistency and EOF checks.
    auto bytes = std::as_bytes(std::span(serialized.data(), serialized.size()));
    lapidary::phf_serial::reader reader(bytes);
    uint32_t width{};
    uint64_t seed{}, rows{}, keys{}, count{};
    if (!reader.read(width) || !reader.read(seed) || !reader.read(rows)
        || !reader.read(keys) || !reader.read(count) || width != 32
        || keys == 0 || rows < 64 || rows < keys || rows != count
        || count != reader.remaining() / sizeof(uint32_t)
        || reader.remaining() % sizeof(uint32_t) != 0) {
        throw std::runtime_error("invalid native artifact layout");
    }
    auto result = Ribbon::deserialize(bytes);
    if (!result) throw std::runtime_error("native artifact deserialization failed");
    return std::move(*result);
}
std::string build(Reader& reader) {
    auto count = reader.number();
    if (count == 0 || count > reader.remaining() / 20) throw std::runtime_error("invalid build count");
    std::vector<std::pair<std::string, uint32_t>> pairs;
    std::unordered_set<std::string> unique;
    pairs.reserve(static_cast<size_t>(count));
    for (uint64_t i = 0; i < count; ++i) {
        auto key = std::string(reader.blob());
        auto value = value_of(reader.blob());
        if (key.empty() || !unique.insert(key).second) throw std::runtime_error("empty or duplicate build key");
        pairs.emplace_back(std::move(key), value);
    }
    reader.finish();
    Ribbon::builder builder;
    for (const auto& [key, value] : pairs) builder.add(key, value);
    auto ribbon = builder.build();
    if (!ribbon) throw std::runtime_error("native ribbon construction failed");
    for (const auto& [key, value] : pairs) {
        if (ribbon->lookup(key) != value) throw std::runtime_error("native member verification failed");
    }
    auto serialized = ribbon->serialize();
    std::string out = "TFR1";
    blob(out, std::string_view(reinterpret_cast<const char*>(serialized.data()), serialized.size()));
    return out;
}
std::string apply(Reader& reader) {
    auto ribbon = checked_artifact(reader.blob());
    auto count = reader.number();
    if (count > reader.remaining() / 8) throw std::runtime_error("invalid apply count");
    std::vector<std::string_view> keys;
    keys.reserve(static_cast<size_t>(count));
    for (uint64_t i = 0; i < count; ++i) keys.push_back(reader.blob());
    reader.finish();
    std::string out = "TFR1";
    number(out, count);
    for (auto key : keys) blob(out, word_of(ribbon.lookup(key)));
    return out;
}
} // namespace
int main(int argc, char** argv) {
    try {
        if (argc != 2) throw std::runtime_error("usage: ribbon_bridge build|apply");
        std::string_view mode(argv[1]);
        if (mode != "build" && mode != "apply") throw std::runtime_error("unknown bridge mode");
        std::string input;
        std::array<char, 8192> buffer{};
        while (std::cin.read(buffer.data(), buffer.size()) || std::cin.gcount()) {
            auto size = static_cast<size_t>(std::cin.gcount());
            input.append(buffer.data(), size);
        }
        if (!std::cin.eof()) throw std::runtime_error("request read failed");
        Reader reader(input);
        if (reader.take(4) != "TFR1") throw std::runtime_error("invalid protocol magic");
        auto output = mode == "build" ? build(reader) : apply(reader);
        std::cout.write(output.data(), static_cast<std::streamsize>(output.size()));
        if (!std::cout) throw std::runtime_error("response write failed");
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

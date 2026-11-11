// Coefficient-only helper: actual returned seed is used directly, never RNG-drawn.
#include <lapidary/retrieval/ribbon_retrieval.hpp>
#include <iostream>
#include <stdexcept>

uint64_t read64() {
    uint64_t value = 0;
    for (int i = 0; i < 8; ++i) {
        const int byte = std::cin.get();
        if (byte < 0) {
            throw std::runtime_error("truncated input");
        }
        value = (value << 8) | uint64_t(byte);
    }
    return value;
}

void write64(uint64_t value) {
    for (int i = 7; i >= 0; --i) {
        std::cout.put(char(value >> (8 * i)));
    }
}

std::string readblob() {
    const auto size = read64();
    if (size > (1 << 24)) {
        throw std::runtime_error("oversized key");
    }
    std::string key(size, '\0');
    std::cin.read(key.data(), size);
    if (!std::cin) {
        throw std::runtime_error("truncated key");
    }
    return key;
}

int main() {
    try {
        char magic[4]{};
        std::cin.read(magic, 4);
        if (std::string(magic, 4) != "FGF1") {
            throw std::runtime_error("invalid protocol");
        }
        const auto seed = read64();
        const auto rows = read64();
        const auto count = read64();
        if (rows < 64 || rows > 1000000 || count > 1000000) {
            throw std::runtime_error("invalid geometry or count");
        }
        std::cout.write("FGF1", 4);
        write64(count);
        for (uint64_t index = 0; index < count; ++index) {
            const auto key = readblob();
            const uint64_t hash = lapidary::membership_fingerprint(key) ^ seed;
            const uint64_t start = rows > 64 ? (hash >> 32) % (rows - 63) : 0;
            uint64_t coefficient = hash * 0xbf58476d1ce4e5b9ULL;
            coefficient ^= coefficient >> 31;
            coefficient |= 1;
            write64(start);
            write64(coefficient);
        }
        if (std::cin.peek() != EOF) {
            throw std::runtime_error("trailing input");
        }
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}

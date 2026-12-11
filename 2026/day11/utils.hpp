#include <iostream>
#include <fstream>
#include <string>
#include <regex>
#include <optional>
#include <vector>
#include <stdexcept>
#include <limits>
#include <cstdlib>
#include <cerrno>

struct Instruction {
    std::string kind;
    long long x;
    std::optional<char> op;
    std::optional<long long> y;
};

namespace {

long long parse_ll(const std::string& token) {
    errno = 0;
    char* end = nullptr;
    const long long val = std::strtoll(token.c_str(), &end, 10);
    if (errno == ERANGE || end == token.c_str() || *end != '\0') {
        throw std::overflow_error("Integer out of range or invalid: " + token);
    }
    return val;
}

long long checked_add(long long a, long long b) {
    constexpr long long kMax = std::numeric_limits<long long>::max();
    constexpr long long kMin = std::numeric_limits<long long>::min();
    if ((b > 0 && a > kMax - b) || (b < 0 && a < kMin - b)) {
        throw std::overflow_error("Signed addition overflow");
    }
    return a + b;
}

long long checked_sub(long long a, long long b) {
    constexpr long long kMax = std::numeric_limits<long long>::max();
    constexpr long long kMin = std::numeric_limits<long long>::min();
    // Computes a - b without forming -b (avoids overflow when b == kMin).
    if ((b < 0 && a > kMax + b) || (b > 0 && a < kMin + b)) {
        throw std::overflow_error("Signed subtraction overflow");
    }
    return a - b;
}

} // namespace

std::vector<Instruction> parse_input(const std::string& path) {
    std::ifstream input(path);

    if (!input.is_open()) {
        throw std::runtime_error("Cannot open file: " + path);
    }

    std::vector<Instruction> instructions;
    std::string line;

    const std::regex ADD(
        R"(^acc = acc \+ (-?[0-9]+)(?: if acc ([<>]) (-?[0-9]+))?$)"
    );

    const std::regex SUB(
        R"(^acc = (-?[0-9]+) - acc(?: if acc ([<>]) (-?[0-9]+))?$)"
    );

    while (std::getline(input, line)) {
        if (!line.empty() && line.back() == '\r') {
            line.pop_back();
        }

        std::smatch m;

        if (std::regex_match(line, m, ADD)) {
            instructions.push_back({
                "add",
                parse_ll(m[1].str()),
                m[2].matched ? std::optional<char>(m[2].str()[0]) : std::nullopt,
                m[3].matched ? std::optional<long long>(parse_ll(m[3].str())) : std::nullopt
            });
        }
        else if (std::regex_match(line, m, SUB)) {
            instructions.push_back({
                "sub",
                parse_ll(m[1].str()),
                m[2].matched ? std::optional<char>(m[2].str()[0]) : std::nullopt,
                m[3].matched ? std::optional<long long>(parse_ll(m[3].str())) : std::nullopt
            });
        }
        else {
            throw std::runtime_error("Invalid instruction: [" + line + "]");
        }
    }

    return instructions;
}

long long run(const Instruction& prog, long long acc) {
    if (prog.op && *prog.op == '<' && !(acc < *prog.y)) {
        return acc;
    }

    if (prog.op && *prog.op == '>' && !(acc > *prog.y)) {
        return acc;
    }

    if (prog.kind == "add") {
        return checked_add(acc, prog.x);
    }
    return checked_sub(prog.x, acc);
}
#pragma once

#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <utility>

using Position = std::pair<int, int>;
enum class Kind { At, From, Between };

struct Rule {
    Kind kind;
    Position position;
    std::string a;
    std::string b;
};

static Position parsePosition(const std::string& s) {
    size_t comma = s.find(',');
    return {std::stoll(s.substr(0, comma)), std::stoll(s.substr(comma + 1))};
}

static long long floordiv(long long a, long long b) {
    long long q = a / b;
    if ((a % b != 0) && ((a < 0) != (b < 0))) --q;
    return q;
}

std::unordered_map<std::string, Rule> readRules(const std::string& filename) {
    std::unordered_map<std::string, Rule> rules;
    std::ifstream f(filename);
    std::string line;

    while (std::getline(f, line)) {
        size_t s = line.find_first_not_of(" \t\r\n");
        if (s == std::string::npos) continue;
        size_t e = line.find_last_not_of(" \t\r\n");
        line = line.substr(s, e - s + 1);

        size_t sep = line.find(" is ");
        std::string location = line.substr(0, sep);
        std::string rest = line.substr(sep + 4);

        Rule r;
        if (rest.rfind("at ", 0) == 0) {
            r.kind = Kind::At;
            r.position = parsePosition(rest.substr(3));
        } else if (rest.rfind("between ", 0) == 0) {
            r.kind = Kind::Between;
            std::string names = rest.substr(8);
            size_t p = names.find(" and ");
            r.a = names.substr(0, p);
            r.b = names.substr(p + 5);
        } else {
            size_t p = rest.find(" from ");
            if (p == std::string::npos) continue;
            r.kind = Kind::From;
            r.position = parsePosition(rest.substr(0, p));
            r.a = rest.substr(p + 6);
        }
        rules[location] = r;
    }
    return rules;
}

Position getPosition(const std::string& node,
           const std::unordered_map<std::string, Rule>& rules,
           std::unordered_map<std::string, Position>& memo) {
    auto it = memo.find(node);
    if (it != memo.end()) return it->second;

    const Rule& rule = rules.at(node);
    Position position;

    switch (rule.kind) {
        case Kind::At:
            position = rule.position;
            break;
        case Kind::From: {
            Position base = getPosition(rule.a, rules, memo);
            position = {base.first + rule.position.first, base.second + rule.position.second};
            break;
        }
        case Kind::Between: {
            Position pa = getPosition(rule.a, rules, memo);
            Position pb = getPosition(rule.b, rules, memo);
            position = {floordiv(pa.first + pb.first, 2),
                   floordiv(pa.second + pb.second, 2)};
            break;
        }
    }

    memo[node] = position;
    return position;
}
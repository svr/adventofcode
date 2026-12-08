#pragma once

#include <fstream>
#include <map>
#include <string>
#include <string_view>

static std::string trim(const std::string& s) {
    const char* ws = " \t\r\n\f\v";
    size_t first = s.find_first_not_of(ws);
    if (first == std::string::npos) return "";
    size_t last = s.find_last_not_of(ws);
    return s.substr(first, last - first + 1);
}

std::map<std::string, std::string> parse_input(const std::string& path) {
    std::map<std::string, std::string> config;
    std::ifstream f(path);
    std::string line;

    while (std::getline(f, line)) {
        line = trim(line);
        if (line.empty()) continue;

        size_t pos = line.find(':');
        if (pos == std::string::npos) continue;

        std::string key = trim(line.substr(0, pos));
        std::string value = trim(line.substr(pos + 1));
        config[key] = value;
    }
    return config;
}

void next_seed(std::string& seed, size_t step) {
    auto start = step - 1;
    auto end = start + step;
    std::string_view part(seed.begin() + start, seed.begin() + end);
    seed.insert(seed.end(), part.rbegin(), part.rend());
}

std::string get_seed(std::string seed, size_t length) {
    size_t i = 1;
    while(seed.size() < length) {
        next_seed(seed, i++);
    }

    return seed;
}

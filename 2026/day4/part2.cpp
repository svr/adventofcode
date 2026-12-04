#include <fstream>
#include <iostream>
#include <string>

#include "utils.hpp"

int main() {
    std::ifstream input("input");
    if (!input.is_open()) {
        std::cerr << "Failed to open input file\n";
        return 1;
    }

    std::string line;
    std::string code;

    while (std::getline(input, line)) {
        if (!line.empty() && line.back() == '\r') {
            line.pop_back();
        }
        code += line;
    }

    std::cout << count_instructions(code) << '\n';
    return 0;
}
#include <fstream>
#include <iostream>

#include "utils.hpp"

int main() {
    size_t instructions = 0;

    std::ifstream input("input");
    if (!input.is_open()) {
        std::cerr << "Failed to open input file\n";
        return 1;
    }

    std::string line;

    while (std::getline(input, line)) {
        if (!line.empty() && line.back() == '\r') {
            line.pop_back();
        }
        if (line.empty()) {
             continue;
        }
        instructions += count_instructions(line);
    }

    std::cout << instructions << '\n';
    return 0;
}
#include <iostream>
#include <fstream>
#include <string>
#include "utils.hpp"

int main() {
    std::ifstream input("input");

    if (!input.is_open()) {
        std::cerr << "Failed to open input file\n";
        return 1;
    }

    std::string program;
    std::getline(input, program);

    const auto distance = get_distance(program, "roygbv");

    std::cout << distance << '\n';

    return 0;
}
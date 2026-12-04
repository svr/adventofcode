#include <iostream>
#include <fstream>
#include <string>
#include "utils.hpp"

int main() {
    std::ifstream input("input");

    if (!input) {
        std::cerr << "Failed to open input file\n";
        return 1;
    }

    std::string program;
    std::getline(input, program);

    const std::string pattern = "roygbv";
    const std::unordered_map<char, int> priority = {
        {'r', 6},
        {'o', 1},
        {'y', 2},
        {'g', 3},
        {'b', 4},
        {'v', 5}
    };

    std::sort(program.begin(), program.end(),
        [&priority](char a, char b) {
            return priority.at(a) > priority.at(b);
        }
    );

    const auto distance = get_distance(program, pattern);

    std::cout << distance << '\n';

    return 0;
}
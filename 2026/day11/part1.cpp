#include <iostream>
#include "utils.hpp"

int main() {
    auto prog = parse_input("input");
    auto acc = 2026LL;

    for (const auto& instruction : prog) {
        acc = run(instruction, acc);
    }

    std::cout << acc << '\n';

    return 0;
}

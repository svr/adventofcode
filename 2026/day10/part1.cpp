#include <iostream>
#include "utils.hpp"

int main() {
    long long product = 1;
    for (const auto& grid : parse_input("input")) {
        product *= solve(grid);
    }
    std::cout << product << '\n';

    return 0;
}
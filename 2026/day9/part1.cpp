#include <iostream>
#include "utils.hpp"

int main() {
    auto grid = parse_input("input");
    solve(grid);

    auto cost = calc_cost(grid);
    std::cout << cost << '\n';
    return 0;
}
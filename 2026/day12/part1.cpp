#include <iostream>
#include "utils.hpp"

int main() {
    const Rooms rooms = parse_input("input");
    const auto answer = solve(rooms);
    std::cout << *answer << '\n';

    return 0;
}
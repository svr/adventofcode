#include "utils.hpp"

int main() {
    auto rules = readRules("input");
    std::unordered_map<std::string, Position> memo;
    const auto& [x, y] = getPosition("SHOVEL", rules, memo);
    std::cout << x << ',' << y << '\n';
    return 0;
}
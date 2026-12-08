#include <iostream>
#include <string_view>

#include "utils.hpp"

int main() {
    const auto& config = parse_input("input");
    const auto start = std::stoull(config.at("Password start")) - 1;
    const auto length = std::stoull(config.at("Password length"));
    const auto& seed = get_seed(config.at("Seed"), start + length);
    const std::string_view password(seed.begin() + start, seed.begin() + start + length);

    std::cout << password << '\n';
    return 0;
}
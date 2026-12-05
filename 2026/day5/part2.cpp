#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <string>
#include <vector>

#include "utils.hpp"

int main() {
    std::ifstream in("input");
    if (!in) {
        std::cerr << "could not open input\n";
        return 1;
    }

    std::string line;
    std::getline(in, line);

    std::vector<std::string> buttons;
    std::istringstream iss(line);
    std::string tok;
    while (iss >> tok) {
        buttons.push_back(tok.substr(1, tok.size() - 2));
    }

    std::set<int64_t> reached = {0};
    std::set<int64_t> frontier = {0};
    while (!frontier.empty()) {
        std::set<int64_t> next;
        for (int64_t state : frontier) {
            for (const auto& button : buttons) {
                int64_t result = step(button, state);
                if (!reached.count(result)) {
                    next.insert(result);
                }
            }
        }
        reached.insert(next.begin(), next.end());
        frontier = std::move(next);
    }

    int64_t sum = 0;
    for (int64_t v : reached) sum += v;
    std::cout << sum << "\n";
}
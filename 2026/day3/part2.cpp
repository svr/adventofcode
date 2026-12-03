#include <algorithm>
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <utility>
#include <array>

using Point = std::pair<int, int>;
using Square = std::array<Point, 4>;

int main() {
    std::set<Point> grid;
    std::set<Square> squares;

    std::ifstream input("input");
    if (!input.is_open()) {
        std::cerr << "Failed to open input file\n";
        return 1;
    }

    std::string line;
    int row = 0;

    while (std::getline(input, line)) {
        for (int col = 0; col < static_cast<int>(line.size()); ++col) {
            if (line[col] == '#') {
                grid.insert({row, col});
            }
        }
        ++row;
    }

    for (auto it1 = grid.begin(); it1 != grid.end(); ++it1) {
        for (auto it2 = std::next(it1); it2 != grid.end(); ++it2) {
            auto [r1, c1] = *it1;
            auto [r2, c2] = *it2;

            int dr = r2 - r1;
            int dc = c2 - c1;

            std::array<std::pair<Point, Point>, 2> candidates = {{
                {{r1 - dc, c1 + dr}, {r2 - dc, c2 + dr}},
                {{r1 + dc, c1 - dr}, {r2 + dc, c2 - dr}}
            }};

            for (const auto& [p1, p2] : candidates) {
                if (grid.contains(p1) && grid.contains(p2)) {
                    Square square = { *it1, *it2, p1, p2 };

                    std::sort(square.begin(), square.end());

                    squares.insert(square);
                }
            }
        }
    }

    std::cout << squares.size() << '\n';

    return 0;
}
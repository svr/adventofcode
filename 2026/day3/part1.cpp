#include <algorithm>
#include <fstream>
#include <iostream>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>

int main() {
    size_t squares = 0;
    std::unordered_map<size_t, std::unordered_set<size_t>> rows_group;

    std::ifstream input("input");
    if (!input.is_open()) {
        std::cerr << "Failed to open input file\n";
        return 1;
    }

    std::string line;
    int row_num = 0;

    while (std::getline(input, line)) {
        for (size_t col = 0; col < line.size(); ++col) {
            if (line[col] == '#') {
                rows_group[row_num].insert(col);
            }
        }
        ++row_num;
    }

    for (const auto& [row, cols] : rows_group) {
        if(cols.size() < 2) {
            continue;
        }
        for (auto it1 = cols.begin(); it1 != cols.end(); ++it1) {
            for (auto it2 = std::next(it1); it2 != cols.end(); ++it2) {
                auto left = *it1;
                auto right = *it2;
                auto side =  (right > left) ? (right - left) : (left - right);
                auto bottom_row = row + side;

                if (!rows_group.contains(bottom_row) ||
                    !rows_group[bottom_row].contains(left) ||
                    !rows_group[bottom_row].contains(right)) {
                        continue;
                }
            ++squares;
            }
        }
    }

    std::cout << squares << '\n';
    return 0;
}
#include <algorithm>
#include <fstream>
#include <iostream>
#include <unordered_map>
#include <utility>
#include <vector>

int main() {
    std::unordered_map<long long, size_t> counts;

    std::ifstream input("input");
    if (!input.is_open()) {
        std::cerr << "Failed to open input file\n";
        return 1;
    }

    long long num;
    while (input >> num) {
        ++counts[num];
    }

    if (counts.size() < 3) {
        std::cerr << "Fewer than 3 distinct numbers in input\n";
        return 1;
    }

    std::vector<std::pair<long long, size_t>> items(counts.begin(), counts.end());
    std::partial_sort(
        items.begin(),
        items.begin() + 3,
        items.end(),
        [](const auto& a, const auto& b) {
            if (a.second != b.second) {
                return a.second < b.second;
            }
            return a.first < b.first;
        }
    );

    auto product = items[0].first * items[1].first * items[2].first;

    std::cout << product << '\n';
    return 0;
}
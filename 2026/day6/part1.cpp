#include <fstream>
#include <iostream>
#include <queue>
#include <sstream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>

int main() {
    std::unordered_map<std::string, std::unordered_set<std::string>> grid;

    std::ifstream in("input");
    std::string line;
    while (std::getline(in, line)) {
        while (!line.empty() && std::isspace(static_cast<unsigned char>(line.back()))) {
            line.pop_back();
        }

        if (line.empty()) {
             continue;
        }

        size_t dash = line.find('-');
        std::string start = line.substr(0, dash);

        std::stringstream rest(line.substr(dash + 1));
        std::string next;
        while (std::getline(rest, next, ',')) {
            grid[start].insert(next);
            grid[next].insert(start);
        }
    }

    std::unordered_map<std::string, int> dist;
    std::queue<std::string> q;
    for (const auto& [node, neighbors] : grid) {
        if (neighbors.size() == 2) {
            dist[node] = 0;
            q.push(node);
        }
    }

    while (!q.empty()) {
        std::string node = q.front();
        q.pop();
        for (const auto& nbr : grid[node]) {
            if (dist.find(nbr) == dist.end()) {
                dist[nbr] = dist[node] + 1;
                q.push(nbr);
            }
        }
    }

    auto it = std::max_element(
        dist.begin(), dist.end(),
        [](const auto& a, const auto& b) {
            return a.second < b.second;
        }
    );

    std::string middle = it->first;

    std::cout << middle << "\n";
    return 0;
}
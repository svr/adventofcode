#include <array>
#include <cctype>
#include <fstream>
#include <functional>
#include <iostream>
#include <queue>
#include <sstream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>

using Grid = std::unordered_map<std::string, std::unordered_set<std::string>>;
using Point = std::pair<int, int>;

std::unordered_map<std::string, int> bfs(const Grid& grid, const std::string& start) {
    std::unordered_map<std::string, int> dist;
    std::queue<std::string> q;
    dist[start] = 0;
    q.push(start);
    while (!q.empty()) {
        std::string node = q.front();
        q.pop();
        for (const auto& nbr : grid.at(node)) {
            if (dist.find(nbr) == dist.end()) {
                dist[nbr] = dist[node] + 1;
                q.push(nbr);
            }
        }
    }
    return dist;
}

int main() {
    Grid grid;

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

    std::vector<std::string> corners;
    for (const auto& [node, nbrs] : grid) {
        if (nbrs.size() == 2) {
             corners.push_back(node);
        }
    }


    const std::string corner1 = corners[0];
    auto dist1 = bfs(grid, corner1);

    std::string corner2 = corners[1];
    for (size_t i = 2; i < corners.size(); ++i) {
        if (dist1[corners[i]] < dist1[corner2]) {
             corner2 = corners[i];
        }
    }

    auto dist2 = bfs(grid, corner2);
    int width = dist1[corner2] + 1;

    std::unordered_map<std::string, Point> local;
    for (const auto& [node, _] : grid) {
        int y = (dist1[node] + dist2[node] - (width - 1)) / 2;
        int x = dist1[node] - y;
        local[node] = {x, y};
    }

    std::vector<std::function<Point(int, int)>> transforms = {
        [](int x, int y) { return Point{x, y}; },
        [](int x, int y) { return Point{-y, x}; },
        [](int x, int y) { return Point{-x, -y}; },
        [](int x, int y) { return Point{y, -x}; },
        [](int x, int y) { return Point{-x, y}; },
        [](int x, int y) { return Point{y, x}; },
        [](int x, int y) { return Point{x, -y}; },
        [](int x, int y) { return Point{-y, -x}; },
    };

    std::unordered_map<std::string, Point> targets = {
        {"1", {47, 30}}, {"2", {29, 59}}, {"3", {56, 35}}
    };
    const std::string query = "2026";

    for (const auto& T : transforms) {
        Point t1 = T(local["1"].first, local["1"].second);
        int dx = targets["1"].first - t1.first;
        int dy = targets["1"].second - t1.second;

        auto place = [&](const std::string& node) {
            Point p = T(local[node].first, local[node].second);
            return Point{p.first + dx, p.second + dy};
        };

        bool ok = true;
        for (const auto& [id, target] : targets) {
            if (place(id) != target) { ok = false; break; }
        }

        if (ok) {
            Point ans = place(query);
            std::cout << ans.first << "," << ans.second << "\n";
            break;
        }
    }
    return 0;
}
#pragma once

#include <fstream>
#include <string>
#include <vector>
#include <limits>
#include <queue>

static bool is_blank(const std::string& s) {
    return s.find_first_not_of(" \t\r\n") == std::string::npos;
}

std::vector<std::vector<std::string>> parse_input(const std::string& path) {
    std::vector<std::vector<std::string>> regions;
    std::vector<std::string> grid;
    std::ifstream in(path);
    std::string line;

    while (std::getline(in, line)) {
        while (!line.empty() && (line.back() == '\r' || line.back() == '\n'))
            line.pop_back();

        if (!is_blank(line)) {
            grid.push_back(line);
        } else if (!grid.empty()) {
            regions.push_back(std::move(grid));
            grid.clear();
        }
    }
    if (!grid.empty())
        regions.push_back(std::move(grid));

    return regions;
}

const std::string OPEN = ".@S";
const int DIRS[4][2] = {{1, 0}, {-1, 0}, {0, 1}, {0, -1}};

std::vector<std::vector<int>> bfs(const std::vector<std::string>& grid,
                                  std::pair<int, int> start) {
    std::vector<std::vector<int>> dist(grid.size());
    for (size_t r = 0; r < grid.size(); ++r)
        dist[r].assign(grid[r].size(), std::numeric_limits<int>::max());

    std::queue<std::pair<int, int>> q;
    dist[start.first][start.second] = 0;
    q.push(start);

    while (!q.empty()) {
        auto [r, c] = q.front();
        q.pop();
        for (const auto& d : DIRS) {
            int nr = r + d[0], nc = c + d[1];
            if (nr >= 0 && nr < (int)grid.size() &&
                nc >= 0 && nc < (int)grid[nr].size() &&
                dist[nr][nc] == std::numeric_limits<int>::max() &&
                OPEN.find(grid[nr][nc]) != std::string::npos) {
                dist[nr][nc] = dist[r][c] + 1;
                q.push({nr, nc});
            }
        }
    }
    return dist;
}

long long solve(const std::vector<std::string>& grid) {
    std::vector<std::pair<int, int>> robots, shelters;
    for (int r = 0; r < (int)grid.size(); ++r)
        for (int c = 0; c < (int)grid[r].size(); ++c) {
            if (grid[r][c] == '@') robots.push_back({r, c});
            else if (grid[r][c] == 'S') shelters.push_back({r, c});
        }

    auto n = robots.size();
    auto m = shelters.size();
    if (m < n)
        throw std::invalid_argument("fewer shelters than robots");

    std::vector<std::vector<int>> cost(n, std::vector<int>(m, std::numeric_limits<int>::max()));
    for (size_t i = 0; i < n; ++i) {
        auto d = bfs(grid, robots[i]);
        for (size_t j = 0; j < m; ++j)
            cost[i][j] = d[shelters[j].first][shelters[j].second];
    }

    std::vector<long long> dp(1u << m, std::numeric_limits<long long>::max());
    dp[0] = 0;

    for (unsigned mask = 0; mask < (1u << m); ++mask) {
        if (dp[mask] == std::numeric_limits<long long>::max()) continue;
        size_t i = __builtin_popcount(mask);   // next robot to place
        if (i >= n) continue;
        for (size_t j = 0; j < m; ++j) {
            if (!(mask & (1u << j)) && cost[i][j] != std::numeric_limits<int>::max()) {
                unsigned nm = mask | (1u << j);
                dp[nm] = std::min(dp[nm], dp[mask] + cost[i][j]);
            }
        }
    }

    long long best = std::numeric_limits<long long>::max();
    for (unsigned mask = 0; mask < (1u << m); ++mask)
        if (__builtin_popcount(mask) == n)
            best = std::min(best, dp[mask]);

    if (best == std::numeric_limits<long long>::max())
        throw std::runtime_error("no valid assignment");
    return best;
}
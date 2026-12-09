#include <array>
#include <cctype>
#include <cstddef>
#include <cstdint>
#include <fstream>
#include <initializer_list>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
#include <unordered_map>


const std::unordered_map<char, int> COST = {
    {'|', 2},
    {'-', 3},
    {'F', 5},
    {'7', 7},
    {'L', 11},
    {'J', 13},
};

enum Dir : std::uint8_t { U, D, L, R };

constexpr std::array<Dir, 4> DIRS{U, D, L, R};

constexpr std::uint8_t bit(Dir d) {
    return static_cast<std::uint8_t>(1u << d);
}

struct Delta {
    int dr, dc;
};

constexpr std::array<Delta, 4> DELTA{{
    {-1, 0},
    { 1, 0},
    { 0, -1},
    { 0, 1},
}};

constexpr std::array<Dir, 4> OPPOSITE{D, U, R, L};

struct Tile {
    char ch;
    std::uint8_t open;
    int cost;
};

constexpr std::array<Tile, 6> TILES{{
    {'|', bit(U) | bit(D),  2},
    {'-', bit(L) | bit(R),  3},
    {'F', bit(D) | bit(R),  5},
    {'7', bit(D) | bit(L),  7},
    {'L', bit(U) | bit(R), 11},
    {'J', bit(U) | bit(L), 13},
}};

constexpr std::uint8_t open_mask(char ch) {
    for (const Tile& t : TILES) {
        if (t.ch == ch) {
            return t.open;
        }
    }
    return 0;
}

constexpr std::array<char, 16> make_shape_table() {
    std::array<char, 16> table{};
    for (const Tile& t : TILES) {
        table[t.open] = t.ch;
    }
    return table;
}

constexpr std::array<char, 16> SHAPE = make_shape_table();

constexpr char shape(std::uint8_t mask) {
    return SHAPE[mask & 0xF];
}

constexpr bool points_at_us(char tile, Dir d) {
    return (open_mask(tile) & bit(OPPOSITE[d])) != 0;
}

constexpr int popcount(std::uint8_t m) {
    int n = 0;
    for (; m; m &= m - 1) {
        ++n;
    }
    return n;
}

std::vector<std::vector<char>> parse_input(const std::string& path) {
    std::ifstream f(path);
    if (!f) {
        throw std::runtime_error("cannot open " + path);
    }

    std::vector<std::vector<char>> grid;
    std::string line;
    while (std::getline(f, line)) {
        while (!line.empty() && std::isspace(static_cast<unsigned char>(line.back()))) {
            line.pop_back();
        }
        if (line.empty()) {
            continue;
        }
        grid.emplace_back(line.begin(), line.end());
    }
    return grid;
}

char tile_at(const std::vector<std::vector<char>>& grid, int r, int c) {
    if (r >= 0 && r < static_cast<int>(grid.size()) &&
        c >= 0 && c < static_cast<int>(grid[r].size())) {
        return grid[r][c];
    }
    return '#';
}

std::pair<std::uint8_t, std::uint8_t>
analyze(const std::vector<std::vector<char>>& grid, int r, int c) {
    std::uint8_t forced = 0, possible = 0;
    for (Dir d : DIRS) {
        char n = tile_at(grid, r + DELTA[d].dr, c + DELTA[d].dc);
        if (points_at_us(n, d)) {
            forced   |= bit(d);
            possible |= bit(d);
        } else if (n == '.') {
            possible |= bit(d);
        }
    }
    return {forced, possible};
}

void solve(std::vector<std::vector<char>>& grid) {
    bool changed = true;
    while (changed) {
        changed = false;
        for (std::size_t r = 0; r < grid.size(); ++r) {
            for (std::size_t c = 0; c < grid[r].size(); ++c) {
                if (grid[r][c] != '.') {
                    continue;
                }

                auto [forced, possible] =
                    analyze(grid, static_cast<int>(r), static_cast<int>(c));
                for (std::uint8_t candidate : {forced, possible}) {
                    if (popcount(candidate) == 2) {
                        grid[r][c] = shape(candidate);
                        changed = true;
                        break;
                    }
                }
            }
        }
    }
}

long long calc_cost(const std::vector<std::vector<char>>& grid) {
    long long total = 0;
    for (std::size_t r = 0; r < grid.size(); ++r) {
        for (std::size_t c = 0; c < grid[r].size(); ++c) {
            if (auto it = COST.find(grid[r][c]); it != COST.end()) {
                total += it->second * (1 + static_cast<long long>(r) + 1000LL * c);
            }
        }
    }
    return total;
}
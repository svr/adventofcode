#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <fstream>
#include <functional>
#include <iostream>
#include <map>
#include <optional>
#include <queue>
#include <string>
#include <tuple>
#include <utility>
#include <vector>

using Grid = std::vector<std::string>;
struct Room { Grid recursive, mundane; };
using Rooms = std::map<char, Room>;

constexpr int DR[4] = {-1, 0, 1, 0};
constexpr int DC[4] = {0, 1, 0, -1};

using Door = std::pair<int, std::int64_t>;        // side, index along that side
using Node = std::tuple<int, int, int, std::int64_t>;  // row, col, side, index
template <class K> using Graph = std::map<K, std::map<K, std::int64_t>>;
using Summaries = std::map<char, Graph<Door>>;

std::string trim(const std::string& s) {
    const auto first = s.find_first_not_of(" \t\r\n");
    if (first == std::string::npos) return "";
    const auto last = s.find_last_not_of(" \t\r\n");
    return s.substr(first, last - first + 1);
}

Rooms parse_input(const std::string& path) {
    enum class Mode { Start, Room, Recursive, Mundane };
    Rooms rooms;
    Mode mode = Mode::Start;
    char room = 0;
    std::ifstream input(path);
    std::string line;
    while (std::getline(input, line)) {
        line = trim(line);
        switch (mode) {
            case Mode::Start:
                if (line.size() > 6 && line.rfind("Room ", 0) == 0) {
                    room = line[6];
                    rooms[room] = {};
                    mode = Mode::Room;
                }
                break;
            case Mode::Room:
                if (line.empty()) mode = Mode::Recursive;
                break;
            case Mode::Recursive:
                if (line.empty()) mode = Mode::Mundane;
                else rooms[room].recursive.push_back(line);
                break;
            case Mode::Mundane:
                if (line.empty()) mode = Mode::Start;
                else rooms[room].mundane.push_back(line);
                break;
        }
    }
    return rooms;
}

template <class K>
std::map<K, std::int64_t> dijkstra(const Graph<K>& graph, const std::vector<K>& sources) {
    std::map<K, std::int64_t> dist;
    using Item = std::pair<std::int64_t, K>;
    std::priority_queue<Item, std::vector<Item>, std::greater<Item>> heap;
    for (const K& s : sources) {
        dist[s] = 0;
        heap.push({0, s});
    }
    while (!heap.empty()) {
        const auto [d, u] = heap.top();
        heap.pop();
        if (d > dist[u]) continue;
        const auto edges = graph.find(u);
        if (edges == graph.end()) continue;
        for (const auto& [v, w] : edges->second) {
            const auto found = dist.find(v);
            if (found == dist.end() || d + w < found->second) {
                dist[v] = d + w;
                heap.push({d + w, v});
            }
        }
    }
    return dist;
}

Graph<Door> mundane_summary(const Grid& grid) {
    const int h = static_cast<int>(grid.size());
    const int w = static_cast<int>(grid[0].size());
    using Cell = std::pair<int, int>;
    auto open = [&](int r, int c) {
        return r >= 0 && r < h && c >= 0 && c < w &&
               grid[static_cast<std::size_t>(r)][static_cast<std::size_t>(c)] == '.';
    };

    Graph<Cell> cells;
    std::map<Door, Cell> doors;
    for (int r = 0; r < h; ++r) {
        for (int c = 0; c < w; ++c) {
            if (!open(r, c)) continue;
            for (int s = 0; s < 4; ++s)
                if (open(r + DR[s], c + DC[s])) cells[{r, c}][{r + DR[s], c + DC[s]}] = 1;
            if (r == 0) doors[{0, c}] = {r, c};
            if (c == w - 1) doors[{1, r}] = {r, c};
            if (r == h - 1) doors[{2, c}] = {r, c};
            if (c == 0) doors[{3, r}] = {r, c};
        }
    }

    Graph<Door> summary;
    for (const auto& [a, start] : doors) {
        const auto dist = dijkstra<Cell>(cells, {start});
        for (const auto& [b, end] : doors) {
            const auto found = dist.find(end);
            if (b != a && found != dist.end()) summary[a][b] = found->second;
        }
    }
    return summary;
}

struct Combined {
    Graph<Node> graph;
    std::map<Node, Door> outer;
};

Combined combine(const Grid& layout, const Summaries& summaries, std::int64_t size) {
    const int rows = static_cast<int>(layout.size());
    const int cols = static_cast<int>(layout[0].size());
    Combined out;
    for (int r = 0; r < rows; ++r)
        for (int c = 0; c < cols; ++c)
            for (const auto& [a, edges] : summaries.at(
                     layout[static_cast<std::size_t>(r)][static_cast<std::size_t>(c)]))
                for (const auto& [b, d] : edges)
                    out.graph[{r, c, a.first, a.second}][{r, c, b.first, b.second}] = d;

    for (auto& [u, edges] : out.graph) {
        const auto [r, c, side, i] = u;
        const int y = r + DR[side], x = c + DC[side];
        if (y >= 0 && y < rows && x >= 0 && x < cols) {
            const Node v{y, x, (side + 2) % 4, i};
            if (out.graph.count(v)) edges[v] = 1;  // step into the neighbour
        } else {
            out.outer[u] = {side, (side % 2 == 0 ? c : r) * size + i};
        }
    }
    return out;
}

std::optional<std::int64_t> solve(const Rooms& rooms, char start_room = 'T', int expansions = 8) {
    Summaries summaries;
    for (const auto& [name, room] : rooms) summaries[name] = mundane_summary(room.mundane);

    auto size = static_cast<std::int64_t>(rooms.at(start_room).mundane.size());
    const auto factor = static_cast<std::int64_t>(rooms.at(start_room).recursive.size());

    for (int depth = 0; depth < expansions; ++depth) {
        Summaries deeper;
        for (const auto& [name, room] : rooms) {
            const Combined level = combine(room.recursive, summaries, size);
            Graph<Door>& summary = deeper[name];
            for (const auto& [u, door] : level.outer) {
                for (const auto& [v, d] : dijkstra<Node>(level.graph, {u})) {
                    const auto found = level.outer.find(v);
                    if (v != u && found != level.outer.end()) summary[door][found->second] = d;
                }
            }
        }
        summaries = std::move(deeper);
        size *= factor;
    }

    const Combined top = combine(rooms.at(start_room).recursive, summaries, size);
    std::vector<Node> entrances;
    for (const auto& [u, door] : top.outer)
        if (door.first == 3) entrances.push_back(u);

    const auto dist = dijkstra<Node>(top.graph, entrances);
    std::optional<std::int64_t> best;
    for (const auto& [u, door] : top.outer) {
        const auto found = dist.find(u);
        if (door.first == 1 && found != dist.end())
            best = best ? std::min(*best, found->second) : found->second;
    }
    return best;
}


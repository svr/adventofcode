#include <string>
#include <unordered_map>

size_t get_distance(const std::string& program, const std::string& pattern) {
    std::unordered_map<char, size_t> positions;

    for(auto i = 0; i < pattern.size(); ++i) {
        positions[pattern[i]] = i;
    }

    const int n = static_cast<int>(pattern.size());

    size_t distance = 0;
    char current_char = 'r';

    for (char next_char : program) {
        size_t current_pos = positions.at(current_char);
        size_t next_pos = positions.at(next_char);
        size_t steps = 0;
        if (next_pos > current_pos) {
            steps = next_pos - current_pos;
        } else {
            steps = n - current_pos + next_pos;
        }

        distance += steps;
        current_char = next_char;
    }

    return distance;
}
#include <vector>
#include <string>

size_t count_instructions(const std::string& code) {
    for(size_t p = 1; p <= code.size(); ++p) {
        std::vector<char> seen(p, '\0');
        bool good = true;

        for(size_t i = 0; i < code.size(); ++i) {
            char c = code[i];
            if(c == '?') {
                continue;
            }
            size_t pos = i % p;
            if(seen[pos] != '\0' && seen[pos] != c) {
                good = false;
                break;
            }
            seen[pos] = c;
        }

        if(good) {
            return p;
        }
    }

    return code.size();
}
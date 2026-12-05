#pragma once
#include <vector>
#include <string>

long long apply(const std::string& button, long long state) {
    if (button == "bksp") {
        return state / 10;
    } else if (button == "oct") {
        char buffer[32];
        snprintf(buffer, sizeof(buffer), "%llo", state);
        return atoll(buffer);
    } else if (std::all_of(button.begin(), button.end(), ::isdigit)) {
        std::string s = std::to_string(state) + button;
        return std::stoll(s);
    } else if (button[0] == '*') {
        return state * std::stoll(button.substr(1));
    } else if (button[0] == '/') {
        return state / std::stoll(button.substr(1));
    } else if (size_t pos = button.find("->"); pos != std::string::npos) {
        std::string from = button.substr(0, pos);
        std::string to = button.substr(pos + 2);
        std::string s = std::to_string(state);
        size_t p = 0;
        while ((p = s.find(from, p)) != std::string::npos) {
            s.replace(p, from.size(), to);
            p += to.size();
        }
        return std::stoll(s);
    }

    throw std::invalid_argument("unknown button: " + button);
}


long long step(const std::string& button, long long state) {
    long long result = apply(button, state);
    return result <= 9999 ? result : state;
}

std::string strip_brackets(const std::string& tok) {
    if (tok.size() < 2) {
         return "";
    }
    return tok.substr(1, tok.size() - 2);
}
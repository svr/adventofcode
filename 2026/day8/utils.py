from math import isqrt

def parse_input(path):
    config = {}
    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if not line or ":" not in line:
                continue
            key, value = line.split(":", 1)
            config[key.strip()] = value.strip()
    return config

def next_seed(seed, step):
    start = step-1
    end = start + step
    part = seed[start:end][::-1]
    return seed + part

def get_seed(seed, length):
    i = 1
    while len(seed) < length:
        seed = next_seed(seed, i)
        i += 1

    return seed

def char_at(seed, p):
    l0 = len(seed)
    while p >= l0:
        d = p - l0 + 1
        n = (isqrt(8 * d + 1) - 1) // 2
        while n * (n + 1) // 2 < d:
            n += 1
        while n > 1 and (n - 1) * n // 2 >= d:
            n -= 1
        prev_len = l0 + n * (n - 1) // 2
        k = p - prev_len
        p = 2 * n - 2 - k
    return seed[p]

def get_password(seed, start, length):
    return "".join(char_at(seed, start + i) for i in range(length))
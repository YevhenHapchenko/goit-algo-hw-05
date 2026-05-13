import timeit

# Алгоритм Боєра-Мура
def boyer_moore(text, pattern):
    m = len(pattern)
    n = len(text)
    if m == 0: return 0
    char_table = {pattern[i]: max(1, m - i - 1) for i in range(m - 1)}
    
    skip = 0
    while n - skip >= m:
        i = m - 1
        while text[skip + i] == pattern[i]:
            if i == 0:
                return skip
            i -= 1
        skip += char_table.get(text[skip + m - 1], m)
    return -1

# Алгоритм Кнута-Морріса-Пратта
def kmp_search(text, pattern):
    m = len(pattern)
    n = len(text)
    if m == 0: return 0
    
    pi = [0] * m
    j = 0
    for i in range(1, m):
        while j > 0 and pattern[i] != pattern[j]:
            j = pi[j-1]
        if pattern[i] == pattern[j]:
            j += 1
        pi[i] = j
    
    j = 0
    for i in range(n):
        while j > 0 and text[i] != pattern[j]:
            j = pi[j-1]
        if text[i] == pattern[j]:
            j += 1
        if j == m:
            return i - m + 1
    return -1

# Алгоритм Рабіна-Карпа
def rabin_karp(text, pattern):
    m = len(pattern)
    n = len(text)
    if m == 0: return 0
    d = 256
    q = 101
    p = 0
    t = 0
    h = 1
    for i in range(m-1):
        h = (h * d) % q
    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q
    for i in range(n - m + 1):
        if p == t:
            if text[i:i+m] == pattern:
                return i
        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i+m])) % q
            if t < 0:
                t = t + q
    return -1

def measure_time(algo, text, pattern):
    return timeit.timeit(lambda: algo(text, pattern), number=10)

def run_benchmarks(file_path, existing_pattern, fake_pattern):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        return f"File {file_path} not found."

    algos = [
        ("Boyer-Moore", boyer_moore),
        ("KMP", kmp_search),
        ("Rabin-Karp", rabin_karp)
    ]

    results = []
    for name, func in algos:
        t_exist = measure_time(func, text, existing_pattern)
        t_fake = measure_time(func, text, fake_pattern)
        results.append((name, t_exist, t_fake))
    
    return results

# Налаштування тестів

if __name__ == "__main__":
    files = [
        ("article1.txt", "алгоритм", "fake_pattern_xyz"),
        ("article2.txt", "пошук", "fake_pattern_xyz")
    ]

    for file_name, exist_p, fake_p in files:
        print(f"\n--- Results for {file_name} ---")
        bench = run_benchmarks(file_name, exist_p, fake_p)
        if isinstance(bench, str):
            print(bench)
            continue
            
        print(f"{'Algorithm':<15} | {'Existing (s)':<12} | {'Fake (s)':<12}")
        print("-" * 45)
        for name, t_e, t_f in bench:
            print(f"{name:<15} | {t_e:<12.5f} | {t_f:<12.5f}")
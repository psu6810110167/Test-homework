import itertools

def alternate(s):
    unique_chars = set(s)
    if len(unique_chars) < 2:
        return 0
    max_len = 0
    
    for pair in itertools.combinations(unique_chars, 2):
        filtered = [c for c in s if c in pair]
        is_alternating = True
        for i in range(1, len(filtered)):
            if filtered[i] == filtered[i-1]:
                is_alternating = False
                break
        if is_alternating:
            max_len = max(max_len, len(filtered))

    return max_len

def suffix_array(s: str) -> list[int]:
    """Calcola il suffix array della stringa s."""
    return sorted(range(len(s)), key=lambda i: s[i:])


s = "banana"
sa = suffix_array(s)
print(sa)  # Output: [5, 3, 1, 0, 4, 2]

# Verifichiamo i suffissi ordinati:
for i in sa:
    print(f"Index {i}: {s[i:]}")
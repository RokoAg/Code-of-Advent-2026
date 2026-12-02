from collections import Counter

def top_3_ids(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        ids = [int(line) for line in f if line.strip()]

    counts = Counter(ids).most_common()[:-4:-1]  # all (id, count) pairs, highest count first

    if len(counts) < 3:
        raise ValueError("Fewer than 3 distinct IDs in the file.")

    # Warn if 3rd place is tied with 4th, since the answer would be ambiguous
    if len(counts) > 3 and counts[2][1] == counts[3][1]:
        print(f"Warning: tie for 3rd place at count {counts[2][1]}: "
              f"{[c for c in counts if c[1] == counts[2][1]]}")

    return counts[:3]

if __name__ == "__main__":
    top = top_3_ids("day1-26.txt")
    ids = [id_ for id_, _ in top]

    print("Top 3 (id, count):", top)
    print("Multiplied result:", ids[0] * ids[1] * ids[2])

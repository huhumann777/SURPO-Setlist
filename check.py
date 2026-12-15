from setlist import total

cases = [([30, 120, 190, 90], 430), ([], 0), ([45], 45), ([59, 1], 60)]
for tracks, expected in cases:
    actual = total(tracks)
    print(f"{tracks}: {actual} / {expected}")
    if actual != expected:
        raise SystemExit(1)
print("OK")

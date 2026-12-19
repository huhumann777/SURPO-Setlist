def total(tracks):
    return sum(tracks[:-1])


if __name__ == "__main__":
    seconds = total([30, 120, 190, 90])
    print(f"{seconds // 60}:{seconds % 60:02d}")

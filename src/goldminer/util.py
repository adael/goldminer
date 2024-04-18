def chunks(lines, n):
    n = max(1, n)
    return (lines[i : i + n] for i in range(0, len(lines), n))

import os
import sys


def solve_block(rows):
    width = max(len(r) for r in rows)
    stride = width + 2
    wall_row = b"#" * stride
    parts = [wall_row]
    for r in rows:
        if len(r) < width:
            r = r + b"#" * (width - len(r))
        parts.append(b"#" + r + b"#")
    parts.append(wall_row)
    grid = b"".join(parts)
    start = grid.find(83)  # 'S'
    goal = grid.find(69)  # 'E'
    if start < 0 or goal < 0:
        return -1
    # Level-by-level BFS over the wall-padded grid: no bounds checks needed.
    seen = bytearray(len(grid))
    seen[start] = 1
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for cell in frontier:
            for nb in (cell - 1, cell + 1, cell - stride, cell + stride):
                if not seen[nb] and grid[nb] != 35:  # '#'
                    if nb == goal:
                        return dist
                    seen[nb] = 1
                    append(nb)
        frontier = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        return
    name = sorted(names)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = []
    block = []
    for line in data.split(b"\n"):
        line = line.rstrip(b"\r")
        if line.strip():
            block.append(line)
        elif block:
            answers.append(str(solve_block(block)))
            block = []
    if block:
        answers.append(str(solve_block(block)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()

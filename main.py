import os

# Maze Runner: fewest 4-directional steps from S to E, or -1.
#
# The rows stay as one bytearray with their line feeds replaced by
# walls and a wall row added above and below.  Every neighbour
# offset (+-1, +-width) then lands inside the array, and a step
# off a row's end or off the grid's edge lands on a wall, never
# wrapping to another row or side.  Visited cells are marked as
# walls in place, so one byte comparison per neighbour decides
# whether it can be entered.  The search expands a whole level
# at a time, so the level number is the step count, and it stops
# the moment E is first reached, which is a shortest path.

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
outp = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp)[0]
with open(os.path.join(inp, name), "rb") as fh:
    data = fh.read()

nl = data.index(b"\n")
cols = int(data[data.index(b" ") + 1:nl])
body = data[nl + 1:]
start = body.index(b"S")
goal = body.index(b"E")
width = cols + 1
grid = bytearray(b"#" * width + body.replace(b"\n", b"#") + b"#" * width)
start += width
goal += width
grid[start] = 35

answer = -1
frontier = [start]
dist = 0
g = grid
w = width
while frontier:
    dist += 1
    nxt = []
    append = nxt.append
    for cell in frontier:
        nb = cell - 1
        if g[nb] != 35:
            if nb == goal:
                answer = dist
                frontier = []
                break
            g[nb] = 35
            append(nb)
        nb = cell + 1
        if g[nb] != 35:
            if nb == goal:
                answer = dist
                frontier = []
                break
            g[nb] = 35
            append(nb)
        nb = cell - w
        if g[nb] != 35:
            if nb == goal:
                answer = dist
                frontier = []
                break
            g[nb] = 35
            append(nb)
        nb = cell + w
        if g[nb] != 35:
            if nb == goal:
                answer = dist
                frontier = []
                break
            g[nb] = 35
            append(nb)
    else:
        frontier = nxt

os.makedirs(outp, exist_ok=True)
with open(os.path.join(outp, name[:-3] + ".out"), "w") as fh:
    fh.write(str(answer) + "\n")

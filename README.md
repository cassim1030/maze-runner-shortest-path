# Maze Runner — Shortest Path Speedrun

[![make.fun · u-bryanphan-maze-runner-shortest-path-speedrun-9f935fd5](https://make.fun/badge/u-bryanphan-maze-runner-shortest-path-speedrun-9f935fd5.svg)](https://make.fun/bounty/u-bryanphan-maze-runner-shortest-path-speedrun-9f935fd5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-maze-runner-shortest-path-speedrun-9f935fd5)
[![rank](https://make.fun/badge/u-bryanphan-maze-runner-shortest-path-speedrun-9f935fd5/cassim1030/maze-runner-shortest-path/rank.svg)](https://make.fun/bounty/u-bryanphan-maze-runner-shortest-path-speedrun-9f935fd5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-maze-runner-shortest-path-speedrun-9f935fd5)
[![reward](https://make.fun/badge/u-bryanphan-maze-runner-shortest-path-speedrun-9f935fd5/cassim1030/maze-runner-shortest-path/reward.svg)](https://make.fun/bounty/u-bryanphan-maze-runner-shortest-path-speedrun-9f935fd5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-maze-runner-shortest-path-speedrun-9f935fd5)

Shortest-path entry for the make.fun competition
[Maze Runner: Shortest Path Speedrun](https://make.fun/c/u-bryanphan-maze-runner-shortest-path-speedrun-9f935fd5).
`main.py` reads one maze from `/input/<id>.in` and writes the fewest
4-directional steps from `S` to `E` (or `-1` when unreachable) to
`/output/<id>.out`. The rows stay as one bytearray with line feeds
replaced by walls plus a wall row above and below, so neighbour
offsets need no edge checks and never wrap; visited cells are marked
as walls in place. A level-at-a-time breadth-first search stops the
moment `E` is first reached. Deterministic: two runs write identical
bytes.

# Snake with Portals — Search Algorithms

A state-space search implementation for a Snake game with walls, apples, wrapping and portals. The completed solver implementation is in `codes/main.py`; the original game engine and browser interface are retained.

- Breadth-first search, depth-first search and iterative deepening
- A* and weighted A*, with nearest/farthest-apple and minimum-spanning-tree heuristics
- Ten map files; comparative search experiments documented in the report
- Local browser interface via WebSockets

## Run

From `codes/`, install the dependencies and launch the original script:

```sh
python -m pip install websockets ipython
python main.py
```

The program opens the browser and uses localhost port 8765. The original interface references separately distributed YekanBakh fonts; font files are intentionally omitted. A supplied incomplete notebook scaffold, cache and OS-generated files are also omitted. The original course engine/interface and maps are included subject to their redistribution permissions.

[Original Persian report (12 pages)](Report.pdf) — student identifier redacted. Pages 7–11 record the original map experiments. The code has not been rerun as part of this publication.

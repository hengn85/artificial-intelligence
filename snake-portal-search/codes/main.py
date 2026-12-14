# SNAKE WITH PORTALS!

# needed libraries
import os
import sys
import asyncio
import websockets
import json
import webbrowser
import time
from IPython.display import display, HTML
from functools import partial
from copy import deepcopy
import heapq
import itertools
from queue import deque
from game import *


# ---------------
# Configs
map_dir_path = "maps"

DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}

DFS_limit = None
IDS_max_depth = 1000
time_limit = 100.0

# ---------------
"""
Snake Needs Your HELP!!

---

Your time to code !

step 1. define your state,

 when traversing the game graph, what would be apporpiate for nodes to contain?

"""
# ------ TODO ------

state = {
    "head": None,
    "body": None,
    "apples": None
}

# ---------------

"""
step 2. now you need to calculate the next state,

 think in the game graph when snake makes a move, what would the next
child node be?
"""
# ------ TODO ------


def next_state(state, board, action):
    """return next state according to the board (look at Map class) and current state and the chosen action"""
    # current values
    head_r, head_c = state["head"]
    body = list(state["body"])  # convert to modifiable list
    apples = set(state["apples"])  # convert to modifiable set

    # direction vectors
    dr, dc = DIRS[action]

    # compute new head position with wrapping
    new_r = (head_r + dr) % board.height
    new_c = (head_c + dc) % board.width
    new_head = (new_r, new_c)

    # portal teleport
    if new_head in board.portals:
        new_head = board.portals[new_head]

    # collision with wall
    if new_head in board.walls:
        return None

    # collision with body (except tail if it moves)
    body_set = set(body)
    tail = body[-1]

    # if apple NOT eaten, tail will move → tail is safe to reuse
    eats_apple = new_head in apples
    if not eats_apple:
        body_set.remove(tail)

    if new_head in body_set:
        return None

    # build new body
    new_body = [new_head] + body
    if eats_apple:
        apples.remove(new_head)       # grow, don't pop tail
    else:
        new_body.pop()                # normal move, remove tail

    # return new state
    return {
        "head": new_head,
        "body": tuple(new_body),
        "apples": frozenset(apples)
    }


# ---------------

"""
step 3. implement solvers!

if the solver finds a path then return path and number of visited nodes

if the solver doesn't find a path or exceeds the time limit return an empty list and number of visited nodes 

you can check if it exceeds the time limit using time.perf_counter() which returns systems current time and time_limit variable defined in config above
"""

# ------ TODO ------


def solve_bfs(game):
    board = game.board
    
    start_head = tuple(game.snake.body[0])
    start_body = tuple(tuple(p) for p in game.snake.body)
    start_apples = frozenset(tuple(a) for a in board.apples)

    if not start_apples:
        return [], 0

    init_state = {"head": start_head, "body": start_body, "apples": start_apples}
    init_key = (start_head, start_body, start_apples)

    queue = [init_state]
    idx = 0 
    
    visited = {init_key}
    parent = {}
    action_from_parent = {}
    visited_nodes = 0

    while idx < len(queue):
        state = queue[idx]
        idx += 1
        visited_nodes += 1
        
        current_key = (state["head"], state["body"], state["apples"])

        for action in ("U", "R", "D", "L"):
            new_state = next_state(state, board, action)
            
            if new_state is None:
                continue

            new_key = (
                new_state["head"],
                new_state["body"],
                new_state["apples"]
            )

            if new_key not in visited:
                visited.add(new_key)
                parent[new_key] = current_key
                action_from_parent[new_key] = action
                
                if not new_state["apples"]:
                    path = []
                    curr = new_key
                    while curr in action_from_parent:
                        path.append(action_from_parent[curr])
                        curr = parent[curr]
                    return path[::-1], visited_nodes

                queue.append(new_state)

    return [], visited_nodes



def solve_dfs(game):

    board = game.board

    init_state = {
        "head": tuple(game.snake.body[0]),
        "body": tuple(tuple(p) for p in game.snake.body),
        "apples": frozenset(tuple(a) for a in board.apples)
    }

    if not init_state["apples"]:
        return [], 0

    stack = [(init_state, [])]

    visited = {
        (init_state["head"], init_state["body"], init_state["apples"])
    }

    visited_nodes = 0

    while stack:

        state, path = stack.pop()
        visited_nodes += 1

        if not state["apples"]:
            return path, visited_nodes

        for action in ("U", "D", "L", "R"):

            new_state = next_state(state, board, action)
            if new_state is None:
                continue

            key = (
                new_state["head"],
                new_state["body"],
                new_state["apples"]
            )

            if key in visited:
                continue

            visited.add(key)
            stack.append((new_state, path + [action]))

    return [], visited_nodes

def depth_limited_search(board, state, state_key, depth_limit, visited, total_visited):
    total_visited.add(state_key)

    if not state["apples"]:
        return [], "success"

    if depth_limit == 0:
        return None, "cutoff"

    visited.add(state_key)
    cutoff_happened = False

    next_state_fn = next_state
    visited_local = visited
    apples_empty = []

    for mv in ("U", "D", "L", "R"):
        new_state = next_state_fn(state, board, mv)
        if new_state is None:
            continue

        nk = (new_state["head"], new_state["body"], new_state["apples"])
        if nk in visited_local:
            continue

        if not new_state["apples"]:
            visited_local.remove(state_key)
            return [mv], "success"

        res, status = depth_limited_search(
            board,
            new_state,
            nk,
            depth_limit - 1,
            visited_local,
            total_visited
        )

        if status == "success":
            visited_local.remove(state_key)
            return [mv] + res, "success"

        if status == "cutoff":
            cutoff_happened = True

    visited_local.remove(state_key)
    return None, "cutoff" if cutoff_happened else "failure"



def solve_ids(game, max_depth=IDS_max_depth):
    board = game.board
    visited_nodes = 0

    initial_state = {
        "head": tuple(game.snake.body[0]),
        "body": tuple(tuple(p) for p in game.snake.body),
        "apples": tuple(sorted(tuple(a) for a in board.apples))
    }

    if not initial_state["apples"]:
        return [], 0

    initial_key = (initial_state["head"], initial_state["body"], initial_state["apples"])

    for depth in range(max_depth + 1):
        visited = {initial_key}
        total_visited = {initial_key}

        path, status = depth_limited_search(
            board,
            initial_state,
            initial_key,
            depth,
            visited,
            total_visited
        )

        visited_nodes += len(total_visited)

        if status == "success":
            return path, visited_nodes

    return [], visited_nodes


"""
DO NOT FORGET TO ADD YOUR HEURISTIC FUNCTIONS' NAME TO THE heuristics LIST BELOW, 
OTHERWISE THE GUI WOULDN'T RECOGNIZE IT."""

# ------ TODO ------


def nearest_apple_heuristic(state, board):
    head = state["head"]
    apples = state["apples"]

    if not apples:
        return 0

    width = board.width
    height = board.height

    min_dist = float("inf")

    for ax, ay in apples:
        dx = abs(head[0] - ax)
        dy = abs(head[1] - ay)

        dx = min(dx, width - dx)
        dy = min(dy, height - dy)

        dist = dx + dy
        min_dist = min(min_dist, dist)

    return min_dist

def farthest_apple_heuristic(state, board):
    head = state["head"]
    apples = state["apples"]

    if not apples:
        return 0

    width = board.width
    height = board.height

    max_dist = 0

    for ax, ay in apples:
        dx = abs(head[0] - ax)
        dy = abs(head[1] - ay)

        dx = min(dx, width - dx)
        dy = min(dy, height - dy)

        dist = dx + dy
        max_dist = max(max_dist, dist)

    return max_dist

def mst_heuristic(state, board):
    head = state["head"]
    apples = list(state["apples"])

    if not apples:
        return 0

    width = board.width
    height = board.height

    def dist(a, b):
        dx = abs(a[0] - b[0])
        dy = abs(a[1] - b[1])
        dx = min(dx, width - dx)
        dy = min(dy, height - dy)
        return dx + dy

    head_dist = min(dist(head, a) for a in apples)

    visited = {apples[0]}
    not_visited = set(apples[1:])
    mst_cost = 0

    while not_visited:
        best = float("inf")
        best_node = None

        for v in visited:
            for u in not_visited:
                d = dist(v, u)
                if d < best:
                    best = d
                    best_node = u

        mst_cost += best
        visited.add(best_node)
        not_visited.remove(best_node)

    return head_dist + mst_cost


heuristics = [nearest_apple_heuristic, farthest_apple_heuristic, mst_heuristic]  # add your heuristics here.
heuristic_map = {func.__name__: func for func in heuristics}


def solve_a_star(game, heuristic, weight=1):
    board = game.board

    start = {
        "head": tuple(game.snake.body[0]),
        "body": tuple(tuple(p) for p in game.snake.body),
        "apples": tuple(sorted(tuple(a) for a in board.apples))
    }

    start_key = (start["head"], start["body"], start["apples"])
    h0 = heuristic(start, board)

    counter = 0
    pq = [(h0, 0, counter, start, [])]

    g_cost = {start_key: 0}
    visited = set()
    visited_nodes = 0

    while pq:
        f, g, _, state, path = heapq.heappop(pq)

        state_key = (state["head"], state["body"], state["apples"])

        if state_key in visited:
            continue

        visited.add(state_key)
        visited_nodes += 1

        if not state["apples"]:
            return path, visited_nodes

        for mv in ("U", "D", "L", "R"):
            ns = next_state(state, board, mv)
            if ns is None:
                continue

            nk = (
                ns["head"],
                tuple(ns["body"]),
                tuple(sorted(ns["apples"]))
            )

            new_g = g + 1

            if nk not in g_cost or new_g < g_cost[nk]:
                g_cost[nk] = new_g
                h = heuristic(ns, board)

                counter += 1

                heapq.heappush(
                    pq,
                    (new_g + weight * h, new_g, counter, ns, path + [mv])
                )

    return [], visited_nodes




# ---------------

"""
Time to see our snake ! 
"""

def is_running_in_jupyter():
    try:
        shell = get_ipython().__class__.__name__
        
        if shell == 'ZMQInteractiveShell':
            return True 
        elif shell == 'TerminalInteractiveShell':
            return False
        else:
            return False
            
    except NameError:
        return False

async def handler(websocket, game, shutdown_event):
    print("Browser connected.")

    await websocket.send(
            json.dumps(
                {
                    "type": "env",
                    "env": "jupyter" if is_running_in_jupyter() else "shell"
                }
            )
        )
    

    try:
        async for message in websocket:
            data = json.loads(message)
            msg_type = data.get("type")

            if msg_type == "init":
                game.reset(map_dir_path + "/" + data.get("map"))
                await websocket.send(json.dumps(game.get_state_dict()))

            elif msg_type == "move":
                key = data.get("key")
                game.move(key)
                await websocket.send(json.dumps(game.get_state_dict()))
            elif msg_type == "solve_ai":
                algo = data.get("algorithm")
                heuristic_name = heuristic_map.get(data.get("heuristic"))
                weight = None
                try:
                    weight = float(data.get("weight"))
                except:
                    pass
                game.reset(map_dir_path + "/" + data.get("map"))
                await websocket.send(json.dumps(game.get_state_dict()))

                moves = []
                start_time = time.perf_counter()

                if algo == "BFS":
                    moves, visited_nodes = solve_bfs(game)
                elif algo == "DFS":
                    moves, visited_nodes = solve_dfs(game)
                elif algo == "IDS":
                    moves, visited_nodes = solve_ids(game, IDS_max_depth)
                elif algo == "A_STAR":
                    moves, visited_nodes = solve_a_star(game, heuristic_name, 1)
                elif algo == "WEIGHTED_A_STAR":
                    moves, visited_nodes = solve_a_star(game, heuristic_name, weight)

                end_time = time.perf_counter()

                execution_time_ms = (end_time - start_time) * 1000

                await websocket.send(
                    json.dumps(
                        {
                            "type": "ai_solution",
                            "moves": moves,
                            "executionTimeMs": execution_time_ms,
                            "visitedNodes": visited_nodes,
                        }
                    )
                )

            elif msg_type == "get-maps":
                map_files = [f for f in os.listdir(map_dir_path) if f.endswith(".txt")]

                await websocket.send(json.dumps({"type": "maps", "maps": map_files}))

            elif msg_type == "get-heuristics":
                await websocket.send(
                    json.dumps(
                        {"type": "heuristics", "heuristics": list(heuristic_map.keys())}
                    )
                )

            elif msg_type == "print-logs":
                log_text = data.get("text")
                display(HTML(log_text))

    except websockets.exceptions.ConnectionClosed:
        print("Browser closed.")
        shutdown_event.set()
    finally:
        print("Browser closed.")
        shutdown_event.set()


async def run_ui(game):

    file_path = os.path.abspath("index.html")
    if not os.path.isfile(file_path):
        print("index.html not found!!, make sure it's in the same path as this file")

    shutdown_event = asyncio.Event()
    bound_handler = partial(handler, game=game, shutdown_event=shutdown_event)

    print("Runnig server on port 8765...")
    async with websockets.serve(bound_handler, "localhost", 8765):
        webbrowser.open(f"file://{file_path}")
        await shutdown_event.wait()


map_file_path = "maps/map01.txt"

print("Welcome to Snake Portals!")
game_instance = Game(map_file_path)
asyncio.run(run_ui(game_instance))

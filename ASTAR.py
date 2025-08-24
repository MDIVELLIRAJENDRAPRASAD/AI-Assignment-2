import math

class State:
    def __init__(self, board, pos, goal):
        """
        board : 2D binary matrix
        pos   : (x, y) current position
        goal  : (x, y) goal position
        """
        self.board = board
        self.pos = pos
        self.goal = goal

    def goalTest(self):
        return self.pos == self.goal
    
    def moveGen(self):
        """Generate all valid 8-directional moves"""
        children = []
        directions = [(-1, -1), (-1, 0), (-1, 1),
                      (0, -1),          (0, 1),
                      (1, -1), (1, 0), (1, 1)]
        x, y = self.pos
        n = len(self.board)

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n and self.board[nx][ny] == 0:
                children.append(State(self.board, (nx, ny), self.goal))
        return children

    def h(self):
        """Heuristic: Euclidean distance to goal"""
        (gx, gy) = self.goal
        (x, y) = self.pos
        return math.sqrt((gx - x) ** 2 + (gy - y) ** 2)

    def k_step_cost(self, other):
        """Cost of one move (can be 1 always)"""
        return 1

    def __str__(self):
        return f"Pos: {self.pos}"

    def __eq__(self, other):
        return self.pos == other.pos

    def __hash__(self):
        return hash(self.pos)


def propagateImprovement(M, parent, g, f, CLOSED):
    for X in M.moveGen():
        if g[M] + M.k_step_cost(X) < g.get(X, float('inf')):
            parent[X] = M
            g[X] = g[M] + M.k_step_cost(X)
            f[X] = g[X] + X.h()
            if X in CLOSED:
                propagateImprovement(X, parent, g, f, CLOSED)


def a_star(start):
    parent = {}
    g = {}
    f = {}

    OPEN = [start]
    CLOSED = []

    parent[start] = None
    g[start] = 0
    f[start] = g[start] + start.h()

    while OPEN:
        N = min(OPEN, key=lambda x: f[x])
        OPEN.remove(N)

        print("Visiting:", N)

        if N.goalTest():
            print("Goal found at:", N.pos)
            # reconstruct path
            path = []
            while N is not None:
                path.append(N.pos)
                N = parent[N]
            path.reverse()
            return path

        CLOSED.append(N)
        for M in N.moveGen():
            if g[N] + N.k_step_cost(M) < g.get(M, float('inf')):
                parent[M] = N
                g[M] = g[N] + N.k_step_cost(M)
                f[M] = g[M] + M.h()
                if M in OPEN:
                    continue
                elif M in CLOSED:
                    propagateImprovement(M, parent, g, f, CLOSED)
                else:
                    OPEN.append(M)

    print("No path found")
    return []


# Example usage

grid = [
    [0, 0, 1, 0],
    [1, 0, 1, 0],
    [1, 0, 0, 0],
    [1, 1, 1, 0]
]

n = len(grid)
start_state = State(grid, (0, 0), (n - 1, n - 1))

path = a_star(start_state)

if path:
    print("Path:", path)
    print("Path length:", len(path))
else:
    print("No path exists")

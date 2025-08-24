from collections import deque

class State:
    def __init__(self, board, pos, goal):
        self.board = board
        self.pos = pos
        self.goal = goal

    def goalTest(self):
        return self.pos == self.goal
    
    def moveGen(self):
        children = []
        directions = [(-1, -1), (-1, 0), (-1, 1),
                      (0, -1),          (0, 1),
                      (1, -1), (1, 0), (1, 1)]
        
        x, y = self.pos
        n = len(self.board)

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < n and self.board[nx][ny] == 0:
                child = State(self.board, (nx, ny), self.goal)
                children.append(child)
        return children

    def __str__(self):
        return f"Pos: {self.pos}"

    def __eq__(self, other):
        return self.pos == other.pos

    def __hash__(self):
        return hash(self.pos)


def bfs(start):
    OPEN = deque([start])
    CLOSED = set()
    parent = {}
    
    parent[start] = None

    while OPEN:
        N = OPEN.popleft()
        print("Visiting:", N)

        if N.goalTest():
            print("Goal reached:", N.pos)
            path = []
            while N is not None:
                path.append(N.pos)
                N = parent[N]
            path.reverse()
            return path

        CLOSED.add(N)

        for M in N.moveGen():
            if M not in CLOSED and M not in OPEN:
                parent[M] = N
                OPEN.append(M)

    print("No path found")
    return []

grid = [
    [0, 0, 1, 0],
    [1, 0, 1, 0],
    [1, 0, 0, 0],
    [1, 1, 1, 0]
]


n = len(grid)
start = State(grid, (0, 0), (n - 1, n - 1))

path = bfs(start)

if path:
    print("Path found:", path)
    print("Path length:", len(path))
else:
    print("No path exists")

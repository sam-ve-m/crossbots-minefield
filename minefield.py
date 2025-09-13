import random

class MineField:
    bombs_density: float = 0.15
    revealed_squares: int = 0
    revealed_board: list
    safe_squares: int
    board: list
    mines: set
    size: int

    def __init__(self, size: int):
        self.size = size
        self._clean_boards()
        self._spread_mines()

    def _clean_boards(self):
        self.revealed_board = [[0]*size for _ in range(size)]
        self.board = [["#"]*size for _ in range(size)]

    def _spread_mines(self):
        self.mines = set()
        bombs = self.size*self.size*self.bombs_density
        while len(self.mines) < bombs:
            x = random.randint(0, self.size-1)
            y = random.randint(0, self.size-1)
            self.mines.add((x, y))

        self.safe_squares = self.size*self.size-len(self.mines)
        for mine in self.mines:
            self._add_mine(*mine)

    def _add_mine(self, x: int, y: int):
        start_y = max(0, y-1)
        end_y = min(self.size, y+2)
        start_x = max(0, x-1)
        end_x = min(self.size, x+2)

        for ny in range(start_y, end_y):
            for nx in range(start_x, end_x):
                if nx == x and ny == y:
                    self.revealed_board[y][x] = "*"
                if self.revealed_board[ny][nx] != "*":
                    self.revealed_board[ny][nx] += 1

    def _reveal_square(self, x: int, y: int):
        if x >= self.size or x < 0:
            return
        if y >= self.size or y < 0:
            return
        if self.board[y][x] != "#" or (x, y) in self.mines:
            return

        self.board[y][x] = self.revealed_board[y][x]
        self.revealed_squares += 1
        self._reveal_square(x+1, y)
        self._reveal_square(x-1, y)
        self._reveal_square(x, y+1)
        self._reveal_square(x, y-1)

    def _input_coordinate(self) -> tuple:
        x, y = map(int, input("Input coordinate (x y): ").split())
        if x < 1 or x > self.size:
            print("Invalid value for x, please insert something between 1 and", self.size)
            return self._input_coordinate()
        if y < 1 or y > self.size:
            print("Invalid value for y, please insert something between 1 and", self.size)
            return self._input_coordinate()
        return x, y

    def _print_board(self):
        print("\n".join(" | ".join(map(str, line)) for line in self.board))

    def _print_revealed_board(self):
        print("\n".join(("| " + " | ".join(map(str, line)) + " |") for line in self.revealed_board))

    def _assert_no_initial_mines(self, x: int, y: int):
        while (x-1, y-1) in self.mines:
            print("There is a bomb at the initial square. Regenerating board...")
            self._clean_boards()
            self._spread_mines()

    def select_coordinate(self, x: int, y: int) -> bool:
        x, y = x-1, y-1
        if (x, y) in self.mines:
            print("You revealed a mine! You lost! What a shame!")
            return False

        self._reveal_square(x, y)
        if self.revealed_squares == self.safe_squares:
            print("You won the game! Congratulations!")
            return False

        return True

    def play(self):
        print("The game is about to start! ")
        self._print_board()

        x, y = self._input_coordinate()
        self._assert_no_initial_mines(x, y)

        while self.select_coordinate(x, y):
            self._print_board()
            x, y = self._input_coordinate()

        self._print_revealed_board()
        print("The game is over!")


if __name__ == "__main__":
    size = int(input("N: "))
    game = MineField(size)
    game.play()

# TODO здесь писать код
class Cell:
    def __init__(self, number):
        self.number = number  # номер клетки
        self.occupied = False
        self.value = None  # 'X' или 'O'

    def set_value(self, symbol):
        if self.occupied:
            raise ValueError(f"Клетка {self.number} уже занята")
        if symbol not in ('X', 'O'):
            raise ValueError("Символ должен быть 'X' или 'O'")
        self.value = symbol
        self.occupied = True

    def clear(self):
        self.value = None
        self.occupied = False


class Board:
    def __init__(self):
        self.cells = [Cell(i) for i in range(1, 10)]

    def display(self):
        for i in range(3):
            row = self.cells[i * 3:(i + 1) * 3]
            print(' | '.join(cell.value if cell.value else str(cell.number) for cell in row))
            if i < 2:
                print('---------')

    def set_value(self, cell_number, symbol):
        if cell_number < 1 or cell_number > 9:
            raise ValueError("Номер клетки должен быть от 1 до 9")
        cell = self.cells[cell_number - 1]
        cell.set_value(symbol)

    def is_full(self):
        return all(cell.occupied for cell in self.cells)

    def clear(self):
        for cell in self.cells:
            cell.clear()

    def check_winner(self, symbol):
        win_positions = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6)
        ]
        for pos in win_positions:
            if all(self.cells[i].value == symbol for i in pos):
                return True
        return False


class Player:
    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol

    def get_move(self):
        while True:
            try:
                move = int(input(f"{self.name} ({self.symbol}), введите номер клетки для хода (1-9): "))
                if move < 1 or move > 9:
                    print("Введите число от 1 до 9.")
                else:
                    return move
            except ValueError:
                print("Пожалуйста, введите число.")


class Game:
    def __init__(self):
        self.board = Board()
        self.player_1 = None
        self.player_2 = None
        self.state_game = False
        self.score = {'X': 0, 'O': 0}

    def initialize_players(self):
        name1 = input("Введите имя игрока 1 (будет 'X'): ").strip() or "Игрок 1"
        name2 = input("Введите имя игрока 2 (будет 'O'): ").strip() or "Игрок 2"
        self.player_1 = Player(name1, 'X')
        self.player_2 = Player(name2, 'O')

    def one_turn(self, player):
        while True:
            try:
                move = player.get_move()
                self.board.set_value(move, player.symbol)
                break
            except ValueError as e:
                print(e)
        self.board.display()

        if self.board.check_winner(player.symbol):
            print(f"Поздравляем, {player.name}! Вы выиграли!")
            self.score[player.symbol] += 1
            return True
        if self.board.is_full():
            print("Ничья!")
            return True
        return False

    def play(self):
        self.board.clear()
        self.board.display()
        self.state_game = True
        current_player, next_player = self.player_1, self.player_2

        while self.state_game:
            finished = self.one_turn(current_player)
            if finished:
                self.state_game = False
            else:
                current_player, next_player = next_player, current_player

    def start(self):
        print("Добро пожаловать в игру Крестики-нолики!")
        self.initialize_players()
        while True:
            self.play()
            print(
                f"Текущий счёт: {self.player_1.name} (X) — {self.score['X']}, {self.player_2.name} (O) — {self.score['O']}")
            again = input("Хотите сыграть ещё раз? (да/нет): ").strip().lower()
            if again != 'да':
                print("Спасибо за игру! До свидания!")
                break


if __name__ == "__main__":
    game = Game()
    game.start()
import random

class SnakeLadderGame:
    def __init__(self, num_players):
        self.players = [0] * num_players
        self.num_players = num_players
        self.snakes = {17: 7, 54: 34, 62: 19, 64: 60, 87: 24, 93: 73, 95: 75, 98: 79}
        self.ladders = {3: 22, 5: 8, 11: 26, 20: 29, 27: 56, 21: 82, 43: 77, 50: 91, 57: 76, 72: 84}
        self.turn = 0

    def roll_die(self):
        return random.randint(1, 6)

    def move_player(self, player_index):
        roll = self.roll_die()
        current_pos = self.players[player_index]
        next_pos = current_pos + roll

        if next_pos > 100:
            return False

        # Snakes or ladders
        if next_pos in self.snakes:
            next_pos = self.snakes[next_pos]
        elif next_pos in self.ladders:
            next_pos = self.ladders[next_pos]

        self.players[player_index] = next_pos

        if next_pos == 100:
            return True

        self.turn = (self.turn + 1) % self.num_players
        return False

    def get_player_positions(self):
        return self.players

    def is_game_over(self):
        return any(pos == 100 for pos in self.players)

    def current_turn(self):
        return self.turn

    def validate_players(self):
        return 2 <= self.num_players <= 4
import sys
import os
sys.path.append(os.path.dirname(__file__))

import streamlit as st
import numpy as np
import pandas as pd
from main_snake import SnakeLadderGame

# 📦 Draw board with players
def render_board(player_positions, size=10):
    board = np.arange(1, size * size + 1).reshape((size, size))
    board = np.flip(board, axis=0)

    board_display = [["" for _ in range(size)] for _ in range(size)]
    player_symbols = ["🔴", "🟢", "🔵", "🟡"]

    for i, pos in enumerate(player_positions):
        if pos > 0:
            row, col = divmod((pos - 1), size)
            row = size - 1 - row
            if (size - row) % 2 == 0:  # zigzag
                col = size - 1 - col
            current = board_display[row][col]
            board_display[row][col] = current + player_symbols[i]

    df = pd.DataFrame(board_display, columns=[str(i+1) for i in range(size)])
    st.dataframe(df, use_container_width=True, height=500)

def main():
    st.set_page_config(page_title="Snake and Ladder", layout="wide")
    st.title("🎲 Snake and Ladder Game")

    num_players = st.number_input("Enter number of players", min_value=2, max_value=4, value=2)
    game = SnakeLadderGame(num_players)

    if st.button("Start Game"):
        st.session_state["game_started"] = True
        st.session_state["game"] = game
        st.session_state["positions"] = game.get_player_positions()
        st.success("Game started!")

    if "game_started" in st.session_state and st.session_state["game_started"]:
        game = st.session_state["game"]
        st.subheader("Current Board")
        render_board(game.get_player_positions())

        if not game.is_game_over():
            player = game.current_turn()
            if st.button(f"Player {player+1} Roll Die 🎲"):
                roll = game.roll_die()
                st.info(f"Player {player+1} rolled a {roll}")
                game.move_player(player)
                st.session_state["positions"] = game.get_player_positions()
                render_board(st.session_state["positions"])

                if game.is_game_over():
                    winner = [i + 1 for i, pos in enumerate(game.get_player_positions()) if pos == 100][0]
                    st.success(f"🏆 Player {winner} wins!")

if __name__ == "__main__":
    main()
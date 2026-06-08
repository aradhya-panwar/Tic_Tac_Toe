import streamlit as st
import numpy as np

def check_winner(b):

    if 3 in np.sum(b, axis=1) or 3 in np.sum(b, axis=0):
        return "X"
    if -3 in np.sum(b, axis=1) or -3 in np.sum(b, axis=0):
        return "O"

    if np.trace(b) == 3 or np.trace(np.fliplr(b)) == 3:
        return "X"

    if np.trace(b) == -3 or np.trace(np.fliplr(b)) == -3:
        return "O"


    if not 0 in b:
        return "DRAW"

    return None



if "board" not in st.session_state:
    st.session_state.board = np.zeros((3, 3), dtype=int)

if "current" not in st.session_state:
    st.session_state.current = 1

if "game_over" not in st.session_state:
    st.session_state.game_over = False

if "winner" not in st.session_state:
    st.session_state.winner = None




st.set_page_config(page_title="Tic Tac Toe", page_icon="🎮")

st.title("🎮 Tic Tac Toe")


if st.session_state.winner:
    if st.session_state.winner == "DRAW":
        st.success("It's a Draw!")
    else:
        st.success(f"🏆 {st.session_state.winner} Wins!")

elif not st.session_state.game_over:
    player = "X" if st.session_state.current == 1 else "O"
    st.info(f"Current Turn: {player}")

board = st.session_state.board



for r in range(3):
    cols = st.columns(3)

    for c in range(3):

        value = board[r, c]

        if value == 1:
            symbol = "❌"
        elif value == -1:
            symbol = "⭕"
        else:
            symbol = " "

        if cols[c].button(
            symbol,
            key=f"{r}-{c}",
            use_container_width=True,
            disabled=st.session_state.game_over
        ):

            if board[r, c] == 0:

                board[r, c] = st.session_state.current

                result = check_winner(board)

                if result:
                    st.session_state.game_over = True
                    st.session_state.winner = result
                else:
                    st.session_state.current *= -1

                st.rerun()



st.write("")

if st.button("🔄 Restart Game", use_container_width=True):
    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = 1
    st.session_state.game_over = False
    st.session_state.winner = None
    st.rerun()
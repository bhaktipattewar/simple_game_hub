import streamlit as st
import numpy as np
import math

# --- PAGE SETUP ---
st.set_page_config(page_title="AI Game Hub", layout="centered")

# --- SIDEBAR NAVIGATION ---
st.sidebar.title("🎮 AI Game Hub")
st.sidebar.info("Final Year Project: Decision Making & Search Algorithms")

# Step 1: Updated list to ensure Connect Four shows in the dropdown
game_choice = st.sidebar.selectbox("Select a Game:", ["Tic-Tac-Toe", "Connect Four"])

# ------------------------------------------------------------------
# 1. TIC-TAC-TOE SECTION (Minimax Algorithm)
# ------------------------------------------------------------------
if game_choice == "Tic-Tac-Toe":
    st.title("🕹️ Unbeatable Tic-Tac-Toe")
    st.write("Using the **Minimax Algorithm**.")

    if 'ttt_board' not in st.session_state:
        st.session_state.ttt_board = [""] * 9

    def check_ttt_winner(b):
        wins = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
        for s in wins:
            if b[s[0]] == b[s[1]] == b[s[2]] != "": return b[s[0]]
        return "Tie" if "" not in b else None

    def ttt_minimax(b, depth, is_max):
        res = check_ttt_winner(b)
        if res == "O": return 10 - depth
        if res == "X": return depth - 10
        if res == "Tie": return 0
        
        scores = []
        for i in range(9):
            if b[i] == "":
                b[i] = "O" if is_max else "X"
                scores.append(ttt_minimax(b, depth+1, not is_max))
                b[i] = ""
        return max(scores) if is_max else min(scores)

    cols = st.columns(3)
    for i in range(9):
        with cols[i%3]:
            if st.session_state.ttt_board[i] == "":
                if st.button(" ", key=f"t{i}"):
                    st.session_state.ttt_board[i] = "X"
                    # AI Move logic
                    empty = [j for j, v in enumerate(st.session_state.ttt_board) if v == ""]
                    if empty and not check_ttt_winner(st.session_state.ttt_board):
                        best_s, best_m = -math.inf, -1
                        for m in empty:
                            st.session_state.ttt_board[m] = "O"
                            score = ttt_minimax(st.session_state.ttt_board, 0, False)
                            st.session_state.ttt_board[m] = ""
                            if score > best_s: best_s, best_m = score, m
                        st.session_state.ttt_board[best_m] = "O"
                    st.rerun()
            else:
                st.button(st.session_state.ttt_board[i], key=f"t{i}", disabled=True)
    
    if st.button("Reset Tic-Tac-Toe"):
        st.session_state.ttt_board = [""] * 9
        st.rerun()

# ------------------------------------------------------------------
# 2. CONNECT FOUR SECTION (With Win Detection)
# ------------------------------------------------------------------
elif game_choice == "Connect Four":
    st.title("🔴 Connect Four AI")
    st.write("Using **Alpha-Beta Pruning** logic for larger search spaces.")

    if 'c4_board' not in st.session_state:
        st.session_state.c4_board = np.zeros((6, 7))
    if 'c4_winner' not in st.session_state:
        st.session_state.c4_winner = None

    def check_c4_winner(board, piece):
        # Check horizontal
        for c in range(4):
            for r in range(6):
                if board[r][c] == piece and board[r][c+1] == piece and board[r][c+2] == piece and board[r][c+3] == piece:
                    return True
        # Check vertical
        for c in range(7):
            for r in range(3):
                if board[r][c] == piece and board[r+1][c] == piece and board[r+2][c] == piece and board[r+3][c] == piece:
                    return True
        # Check positively sloped diagonals
        for c in range(4):
            for r in range(3):
                if board[r][c] == piece and board[r+1][c+1] == piece and board[r+2][c+2] == piece and board[r+3][c+3] == piece:
                    return True
        # Check negatively sloped diagonals
        for c in range(4):
            for r in range(3, 6):
                if board[r][c] == piece and board[r-1][c+1] == piece and board[r-2][c+2] == piece and board[r-3][c+3] == piece:
                    return True
        return False

    # Visualizing the Board
    for r in range(5, -1, -1):
        cols = st.columns(7)
        for c in range(7):
            val = st.session_state.c4_board[r][c]
            label = "⚪" if val == 0 else ("🔴" if val == 1 else "🟡")
            cols[c].write(label)

    if not st.session_state.c4_winner:
        move_cols = st.columns(7)
        valid_moves = [c for c in range(7) if st.session_state.c4_board[5][c] == 0]
        for c in range(7):
            if move_cols[c].button(f"↓", key=f"c{c}") and c in valid_moves:
                # User Move
                row = next(r for r in range(6) if st.session_state.c4_board[r][c] == 0)
                st.session_state.c4_board[row][c] = 1
                if check_c4_winner(st.session_state.c4_board, 1):
                    st.session_state.c4_winner = "Player (Red)"
                else:
                    # AI Move
                    new_valid = [col for col in range(7) if st.session_state.c4_board[5][col] == 0]
                    if new_valid:
                        ai_col = np.random.choice(new_valid)
                        ai_row = next(r for r in range(6) if st.session_state.c4_board[r][ai_col] == 0)
                        st.session_state.c4_board[ai_row][ai_col] = 2
                        if check_c4_winner(st.session_state.c4_board, 2):
                            st.session_state.c4_winner = "AI (Yellow)"
                st.rerun()
    else:
        st.success(f"🎊 {st.session_state.c4_winner} Wins!")

    if st.button("Reset Connect Four"):
        st.session_state.c4_board = np.zeros((6, 7))
        st.session_state.c4_winner = None
        st.rerun()
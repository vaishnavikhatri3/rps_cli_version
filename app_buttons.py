import streamlit as st
import random

# -------------------------------
# Page setup
# -------------------------------
st.set_page_config(page_title="Adaptive RPS", page_icon="🎮")

st.title("Adaptive Rock–Paper–Scissors")
st.caption(
    "This is not about winning.\n"
    "It is a small experiment to observe decision patterns during play."
)

# -------------------------------
# Session state initialization
# -------------------------------
if "game_active" not in st.session_state:
    st.session_state.game_active = True

if "round" not in st.session_state:
    st.session_state.round = 1

if "player_moves" not in st.session_state:
    st.session_state.player_moves = []

if "computer_moves" not in st.session_state:
    st.session_state.computer_moves = []

if "results" not in st.session_state:
    st.session_state.results = []

if "wants_deep_analysis" not in st.session_state:
    st.session_state.wants_deep_analysis = None


def get_computer_move(player_history):
    """
    Quiet adaptation:
    - If a pattern is noticeable, gently counter it.
    - Otherwise, behave randomly.
    """
    if len(player_history) < 3:
        return random.choice(["rock", "paper", "scissors"])

    freq = {
        "rock": player_history.count("rock"),
        "paper": player_history.count("paper"),
        "scissors": player_history.count("scissors")
    }

    # to Handle tie in frequency
    max_freq = max(freq.values())
    top_moves = [m for m, f in freq.items() if f == max_freq]

    predicted = random.choice(top_moves)

    counter = {
        "rock": "paper",
        "paper": "scissors",
        "scissors": "rock"
    }

    return counter[predicted]


def decide_winner(player, computer):
    if player == computer:
        return "Tie"
    if (
        (player == "rock" and computer == "scissors") or
        (player == "paper" and computer == "rock") or
        (player == "scissors" and computer == "paper")
    ):
        return "You win"
    return "Computer wins"

if st.session_state.game_active:

    st.subheader(f"Round {st.session_state.round}")

    player_choice = st.radio(
        "Choose your move:",
        ["rock", "paper", "scissors"],
        horizontal=True
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Play this round"):
            computer_choice = get_computer_move(st.session_state.player_moves)
            result = decide_winner(player_choice, computer_choice)

            st.session_state.player_moves.append(player_choice)
            st.session_state.computer_moves.append(computer_choice)
            st.session_state.results.append(result)

            st.success(
                f"You chose **{player_choice}** | "
                f"Computer chose **{computer_choice}** → **{result}**"
            )

            st.session_state.round += 1

    with col2:
        if st.button("End session"):
            st.session_state.game_active = False


# -------------------------------
# Observations (Always shown)
# -------------------------------
if not st.session_state.game_active:

    st.header("Observations")

    total_rounds = len(st.session_state.player_moves)

    if total_rounds == 0:
        st.write("No rounds were played.")
    else:
        st.write(f"Total rounds played: **{total_rounds}**")

        freq = {
            "rock": st.session_state.player_moves.count("rock"),
            "paper": st.session_state.player_moves.count("paper"),
            "scissors": st.session_state.player_moves.count("scissors")
        }

        st.write("Your move distribution:")
        st.write(freq)

        st.write(
            """
These are observations, not judgments.  
They describe patterns from this session only.
"""
        )

    st.divider()

    # -------------------------------
    # Consent-based deeper reflection
    # -------------------------------
    if total_rounds >= 5 and st.session_state.wants_deep_analysis is None:
        st.subheader("Would you like a deeper reflection?")
        col1, col2 = st.columns(2)

        with col1:
            if st.button("Yes, show deeper insights"):
                st.session_state.wants_deep_analysis = True

        with col2:
            if st.button("No, keep it basic"):
                st.session_state.wants_deep_analysis = False

    # -------------------------------
    # Deeper Reflection (Optional)
    # -------------------------------
    if st.session_state.wants_deep_analysis:

        st.subheader("Deeper Reflection")

        dominant_move = max(freq, key=freq.get)
        dominance_ratio = freq[dominant_move] / total_rounds

        if dominance_ratio > 0.5:
            st.write(
                f"""
You showed a noticeable preference for **{dominant_move}**.

This can reflect **comfort-based decision-making** —
sticking with a familiar option during uncertainty.
"""
            )
        else:
            st.write(
                """
Your choices were fairly balanced.

This suggests an **exploratory style** —
testing options rather than committing early.
"""
            )

        st.write(
            """
This is not a personality assessment.  
It is a lightweight behavioral snapshot from this game only.
"""
        )

    if st.session_state.wants_deep_analysis is False:
        st.write("Session ended with basic observations only.")

    st.divider()

    st.caption(
        """
**What this project does NOT do:**
- It does not guarantee winning
- It does not judge personality

This project treats the game as a **behavior study**, not a competition.
"""
    )



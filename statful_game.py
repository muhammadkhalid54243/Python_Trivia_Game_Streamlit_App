import streamlit as st

from src.ask_question import asked_questions
from  src.questions import questions

# --- Main Application Logic ---

# 1. Initialize session state variables
if 'current_index' not in st.session_state:
    st.session_state['current_index'] = 0
if 'score' not in st.session_state:
    st.session_state['score'] = 0
if 'quiz_finished' not in st.session_state:
    st.session_state['quiz_finished'] = False
if 'user_answer_input' not in st.session_state:
    # This key stores the current value of our single text input widget
    st.session_state['user_answer_input'] = ""
if 'asked_list' not in st.session_state:
    # Store the specific list of 5 random questions the user will answer
    st.session_state['asked_list'] = asked_questions.ask()
if 'all_q_and_a' not in st.session_state:
    # Store the complete answer key dictionary
    st.session_state['all_q_and_a'] = questions.questions()


def handle_submission():
    """Callback function to check the answer and advance the game state."""
    current_q_text = st.session_state['asked_list'][st.session_state['current_index']]
    correct_answer = st.session_state['all_q_and_a'][current_q_text].strip().lower()
    user_response = st.session_state['user_answer_input'].strip().lower()

    if user_response == correct_answer:
        st.session_state['score'] += 1
        # Optional: Add temporary feedback here if desired
        st.success("Correct!")
    else:
        st.error("Wrong!!")
        st.markdown(f"### correct answer is {correct_answer}")

    # Advance the question index
    if st.session_state['current_index'] < len(st.session_state['asked_list']) - 1:
        st.session_state['current_index'] += 1
        st.session_state['user_answer_input'] = "" # Clear the input box for the next question
    else:
        st.session_state['quiz_finished'] = True


# --- UI Rendering ---

st.title("Quiz Game")

if st.session_state['quiz_finished']:
    st.header("Game Over!")
    st.write(f"You finished the game. Your final score is: **{st.session_state['score']} out of {len(st.session_state['asked_list'])}**")

else:
    # Display the current question
    current_index = st.session_state['current_index']
    current_question = st.session_state['asked_list'][current_index]

    st.write(f"Question: [{current_index + 1}/{len(st.session_state['asked_list'])}]")
    st.subheader(current_question)

    # Use a single text_input widget with a consistent key
    st.text_input(
        "Enter your answer here",
        key="user_answer_input",
        value=st.session_state['user_answer_input'] # Initialize with current session state value
    )

    # Use the button with an on_click callback
    st.button("Submit and Next Question", on_click=handle_submission)

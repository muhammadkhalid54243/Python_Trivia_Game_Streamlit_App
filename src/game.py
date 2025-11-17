import streamlit as st

from .ask_question import asked_questions
from  .questions import questions

class Game:
    def __init__(self, asked, questions):
        self.asked_questions = asked
        self.questions = questions
        self.score = 0
        
    def game(self):
        st.session_state
        all_question = self.questions.questions()
        asked_questions = self.asked_questions.ask()
        for indx, question in enumerate(asked_questions):
            st.session_state.input = question
            st.write(f"Question: [{indx+1}/5]")
            st.subheader(question)
            answer = st.text_input("Enter your answer here",key= input)
            st.session_state.input = asked_questions[indx+1]
            print(st.session_state)
            if answer == all_question[question]:
                self.score +=1
        return f"You're score is {self.score}"

game = Game(asked_questions,questions)

game.game()
            
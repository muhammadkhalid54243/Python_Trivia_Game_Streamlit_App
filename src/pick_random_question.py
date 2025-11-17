import random

from .questions import questions

class RandChoice:
    def __init__(self,questions):
        self.questions = questions
    
    def ran_ques(self):
        question_dict = self.questions.questions()
        question_list = list(question_dict.keys())
        
        selected_questions = list(random.sample(question_list,5))
        return selected_questions

picker = RandChoice(questions)
        

from .pick_random_question import picker
from .questions import questions

class Ask:
    def __init__(self,picker,questions):
        self.picker = picker
        self.question = questions
    
    def ask(self):
        asking_questions = [x for x in self.picker.ran_ques()]
        return asking_questions

asked_questions = Ask(picker, questions)
        
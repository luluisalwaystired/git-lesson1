import random

class ExamQuiz:
    def __init__(self):
        self.questions = [
            {
                "question": "What is the capital of France?",
                "options": ["A) London", "B) Paris", "C) Berlin", "D) Madrid"],
                "answer": "B"
            },
            {
                "question": "What is 2 + 2?",
                "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
                "answer": "B"
            },
            {
                "question": "Which planet is closest to the Sun?",
                "options": ["A) Venus", "B) Earth", "C) Mercury", "D) Mars"],
                "answer": "C"
            },

            
        ]
        self.score = 0
        self.total = 0

    def display_question(self, q_data):
        print(f"\n{q_data['question']}")
        for option in q_data['options']:
            print(option)

    def check_answer(self, user_answer, correct_answer):
        return user_answer.upper() == correct_answer

    def run_quiz(self):
        random.shuffle(self.questions)
        print("=== Exam Quiz Helper ===")
        print(f"Total Questions: {len(self.questions)}\n")

        for question in self.questions:
            self.display_question(question)
            user_input = input("Your answer (A/B/C/D): ").strip()
            
            if self.check_answer(user_input, question['answer']):
                print("✓ Correct!")
                self.score += 1
            else:
                print(f"✗ Wrong! Correct answer: {question['answer']}")
            
            self.total += 1

        self.show_results()

    def show_results(self):
        percentage = (self.score / self.total) * 100
        print(f"\n=== Results ===")
        print(f"Score: {self.score}/{self.total}")
        print(f"Percentage: {percentage:.1f}%")

if __name__ == "__main__":
    quiz = ExamQuiz()
    quiz.run_quiz()
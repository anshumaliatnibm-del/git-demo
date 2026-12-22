import json
QUESTIONS_FILE = "questions.json"

class Player:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.score = 0

class Question:
    def __init__(self, prompt, answer):
        self.prompt = prompt
        self.answer = answer

    def is_correct(self, reply):
        return reply.strip().lower() == self.answer.strip().lower()

def load_questions(filename):
    with open(filename, "r") as file:
        data = json.load(file)

    questions = []

    for item in data:
        questions.append(Question(item["prompt"], item["answer"]))

    return questions

def play(player, questions):
    player.score = 0

    for question in questions:
        reply = input(question.prompt + " ")

        if question.is_correct(reply):
            player.score += 1
            print("Correct!")
        else:
            print(f"Incorrect! The answer is {question.answer}")

    print(f"Game Over, {player.name}! Your final score is {player.score}/{len(questions)}")


def ask_age():
    while True:
        age_text = input("Enter your age: ")

        try:
            return int(age_text)
        except ValueError:
            print("Please enter a valid number")

def ask_name():
    name = input("Enter your name: ")

    while not name.strip():
        name = input("Please enter your name: ")

    return name

def main():
    print("Welcome to the Quiz Game!")
    name = ask_name()
    age = ask_age()

    player = Player(name, age)
    questions = load_questions(QUESTIONS_FILE)
    play(player, questions)

if __name__ == "__main__":
    main()
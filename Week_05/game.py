
import json
from pathlib import Path


class Player:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.score = 0


def create_player():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    return Player(name, age)


class Question:
    def __init__(self, prompt, answer):
        self.prompt = prompt
        self.answer = answer

    def check_answer(self, reply):
        cleaned_reply = reply.strip().lower()
        cleaned_answer = self.answer.strip().lower()
        return cleaned_reply == cleaned_answer


def load_questions(filename):
    with filename.open(encoding="utf-8") as file:
        records = json.load(file)

    questions = []
    for record in records:
        prompt = record["prompt"]
        answer = record["answer"]
        questions.append(Question(prompt, answer))

    return questions


def play(player, questions):
    player.score = 0

    for question in questions:
        reply = input(question.prompt + " ")
        if question.check_answer(reply):
            player.score += 1

    total = len(questions)
    print(f"{player.name}, you scored {player.score} out of {total}.")


if __name__ == "__main__":
    player = create_player()
    questions = load_questions(Path(__file__).with_name("questions.json"))
    play(player, questions)
    play(player,questions)
  
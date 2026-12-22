import json
from pathlib import Path

# 01. Represent the player
# Create a Player class that stores the player’s name, age, and score. 
# Each new player should start with a score of 0. 
# Ask for the player’s name and age when the program starts.

class Player:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.score = 0

def create_player():
    
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    return Player(name, age)

# 02. Represent and check a question
#Create a Question class that stores a question prompt and its correct answer. 
#Use .strip() and .lower() on both the player’s reply and the stored answer before comparing 

class Question:
    def __init__(self, prompt, answer):
        self.prompt = prompt
        self.answer = answer

    def check_answer(self, reply):
        cleaned_reply = reply.strip().lower()
        cleaned_answer = self.answer.strip().lower()
        return cleaned_reply == cleaned_answer
    
# 03. Load questions from a file
#Tip. Use json.load() to read the file. It will give you a list of dictionaries. 

def load_questions(filename):
    with filename.open(encoding="utf-8") as file:
          records = json.load(file)
          questions = []
          for record in records:
             prompt = record["prompt"]
             answer = record["answer"]
             questions.append(Question(prompt, answer))

          return questions


# 04 Run the quiz and display the score
#Write a play() function that receives a player and a list of questions. 
#Tip. Use a for loop to visit each question. Let the question’s checking method decide whether
#  the reply is correct. Use len(questions) to find the total number of questions.
#. At the end, display the player’s name and score, for example “Mia, you scored 2 out of 3.”

def play(player, questions):
    player.score = 0

    for question in questions:
        reply = input(question.prompt + " ")
        if question.check_answer(reply):
            player.score += 1

    total = len(questions)
    print(f"{player.name}, you scored {player.score} out of {total}. Good job..!!")


if __name__ == "__main__":
    player = create_player()
    print("path ",Path(__file__).with_name("questions.json"))
    questions = load_questions(Path(__file__).with_name("questions.json"))
    play(player, questions)
    #play(player,questions)


# prompt": "What is the capital of New Zealand?", "answer": "Wellington"},
#   {"prompt": "What is 2 + 2?", "answer": "4"},
#   {"prompt": "What is the largest planet?", "answer": "Jupiter"}




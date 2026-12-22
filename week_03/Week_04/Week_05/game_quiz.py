# 01. Represent the player
# Create a Player class that stores the player’s name, age, and score. 
# Each new player should start with a score of 0. 
# Ask for the player’s name and age when the program starts.

print("  ")
name = str(input("Enter your name :"))
age = int(input("enter your age"))


# 02. Represent and check a question
#Create a Question class that stores a question prompt and its correct answer. 
#Use .strip() and .lower() on both the player’s reply and the stored answer before comparing 

# 03. Load questions from a file
#Tip. Use json.load() to read the file. It will give you a list of dictionaries. 

import json

with open("questions.json", encoding="utf-8-sig") as file:
     lines = file.readlines()
qu_count = 0

# for line in lines:
#     if "fairy" in line.lower():
#         fairy_count+=1
# summary = f"Lines containing 'fairy ':{fairy_count}"



# 04 Run the quiz and display the score
#Write a play() function that receives a player and a list of questions. 
#Tip. Use a for loop to visit each question. Let the question’s checking method decide whether
#  the reply is correct. Use len(questions) to find the total number of questions.
#. At the end, display the player’s name and score, for example “Mia, you scored 2 out of 3.”

def play(name,question)
     




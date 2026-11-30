
#Greet the User by Name​
#Write a Python program that asks the user to enter their first and last names, separated by a single space.
# The user may type the names in lowercase, uppercase, or a mix of both.​
#Your program should:​
#Use find() to locate the space between the names.​
#Use string slicing to extract the first and last names.​
#Use capitalize() on each name.​
#Print Hi followed by the two names.​

full_name = input("Please enter your full name: ")

#1 find() to locate the space between the names
space_index = full_name.find(" ")

#string slicing
first_name = full_name[:space_index]
last_name = full_name[space_index+1:]

first_name = first_name.capitalize()
last_name = last_name.capitalize()

print("Hi ", first_name, last_name)

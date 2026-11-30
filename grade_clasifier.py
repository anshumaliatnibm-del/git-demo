
# take student's score as input
# Assign a grade based on the score grade should be A,B,C,D or F

#Ask for user  input format as list

user_input =  (input ("Enter student's score as a list : "))

score_list = eval(user_input)
score_list_original = score_list[:]

# Utilize a list to store scores and their corresponding grades.
#Iterate over the list of scores using a loop
#   A 90 and above
#   B 80 to 89
#   C 70 to 79
#   D 60 to 69
#   F below 60
#print student's score ( keep 1 place after point) along with their respective grade. 

l_index = 0
# Iterate
for score in score_list_original:
    l_index = l_index +1
    if score >= 90:
        grade = "A"
    elif 80 <= score <= 89:
        grade = "b"
    elif 70 <= score <= 79:
        grade = "C"
    elif 60 <= score <= 69:
        grade = "D"
    else:
        grade = "F"

    score_list.insert(l_index, grade)
    l_index = l_index +1

print(f" student's score with grade :  ",score_list)
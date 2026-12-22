# numbers = [1,2,3]
# sequence = [] # new list
# for n in numbers:
#     sequence.append(n ** 2) # add new value multiply by 2
# print(sequence)

# Rewrite the loop as a comprehension

numbers = [1,2,3]
squares = [n ** 2 for n in numbers]
print(squares)


# print even number 
# numbers = [1,2,3,4,5,6]
# even_squares = [
#     n ** 2
#   for  n in numbers
# if n%2 ==0
# ]
# print(even_squares)

# # print odd number 
# numbers = [1,2,3,4,5,6]
# even_squares = [
#     n ** 2
#   for  n in numbers
# if n%2 == 1
# ]
# print(even_squares)

# Mearge scores
# scores ={"Mia":48,"Leo":71}
# updates ={"Mia":56,"Ana":45}

# merge_score = {**scores,**updates}
# # validate > 50 
# filter 
# print(filter)

# repeat generating random number between 1 and 5

# import random
# for _ in range(3):
#     print(random.randint(1,6))

# name,_ = ("Mia",21)

# for _ in range(3):
#  print(name)
# print(1_000 +25)

# names =["Mia","Leo"]

# for number,name in  enumerate(names,start=1):
#  print(f"{number}.{name}")


#rows = [("Leo",60),]


# actions =[]
# for n in range(3):
#   actions.append(lambda n=n : n)
# print([fn() for fn in actions])

# def count_up_to(limit):
#     for number in range(1, limit + 1):
#         yield number
# # generate the code

# counter = count_up_to(3)
# print(next(counter))  # 1
# print(next(counter))  # 2
# print(next(counter))  # 3

# def steps():
#     yield 10
#     yield 20
#     yield 30

# values = steps()
# print(next(values))  # 10
# for value in values:
#     print(value)     # 20, then 30

# def count_forever():
#     number = 1
#     while True:
#         yield number
#         number += 1

# counter = count_forever()

# for _ in range(3): # display untill 3
#     print(next(counter))
# # 1, then 2, then 3

# numbers = [1, 2, 3]

# squares = (n ** 2 for n in numbers)
# print(sum(squares))
# # 14
# squares = (n ** 2 for n in numbers)
# print(list(squares))
# # []

# from sys import getsizeof

# values = [n for n in range(10_000)]
# stream = (n for n in range(10_000))

# print(getsizeof(values), getsizeof(stream))
# print(sum(values), sum(stream))
# # 49995000 49995000

# values = (n * 10 for n in range(3))
# print(next(values))
# print(list(values))
# print(list(values))

# name = "Tea cost"
# price = 4.5
# discount = 0.2

# line = (f"{name} | ${price:.2f} | " f"{discount:.0%}")
# print(line)
# # Tea | $4.50 | 20%

# rank the student lisst

names = ["Mia", "Leo", "Ana", "Tui"]
scores = [72, 45, 80, 50]

pairs = zip(names, scores, strict=True)

# validation scores grater than 50
passing = [(n, s) for n, s in pairs if s >= 50]

#sorting row[1] score with desending
ranked = sorted(
    passing, key=lambda row: row[1], reverse=True
)

for i, (name, score) in enumerate(ranked, start=1):
    print(f"{i}. {name}: {score}")


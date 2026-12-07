#data = open("junk.txt")  # Default is open for reading
#for line in data:  # Processes file line by line
 #   print(line[0:-1])  # Print the line without its final \n char
#data.close() # Do not need the file any more

#infile = open("mean_temprature.txt", "r")

#mean_temps = []
#for line in infile:
 #   print(line[0:-1])
 #   data = line.split()
 #   mean_temp = float(data[3])
 #  mean_temps.append(mean_temp)
#print(max(mean_temps))
#infile.close()

# format date 
# select date,amount,period
#infile = open("christchurch_sunshine.csv", "r")

#for line in infile:
#   print(line[0:-1])
 
#infile.close()

# with open("christchurch_sunshine.csv", encoding="utf-8") as file:
#     line = file.readline()
#     while line and line.strip(): # until empty line
#         line = file.readline()
#     file.readline()  # Skip the section heading.
#     file.readline()  # Skip the column header.
#     for line in file: # read the file until get empty line
#         if not line.strip(): 
#             break
#         fields = line.strip().split(",")
#         date = fields[1] # Date
#         # float(fields[3]  Period(Hrs)
#        # print(int(date[4:6]), int(date[6:8]), float(fields[3]))
#         print(int(date[4:6]), int(date[6:8]), float(fields[3]))


# with open("christchurch_sunshine.csv", encoding="utf-8") as file:
#     lines = file.readlines()

# for index, line in enumerate(lines):
#     if line.startswith("Station,Date"):
#         first_row = index + 1
#         break

# for line in lines[first_row:]:
#     if line.startswith("Christchurch Aero,"):
#         process_data_line(line)


# def process_data_line(line):
#     fields = line.strip().split(",")
#     date = fields[1]
#     month = int(date[4:6])
#     day = int(date[6:8])
#     sunshine = float(fields[3])
#     print(month, day, sunshine)
 
# with open("christchurch_sunshine.csv", encoding="utf-8") as file:
#     # Read through the station information until the first blank line.
#     line = file.readline()
#     while line and line.strip():
#         line = file.readline()
 
#     file.readline()  # Skip the section heading.
#     file.readline()  # Skip the column header.
 
#     for line in file:
#         if not line.strip():
#             break
#         process_data_line(line)

# Example 1: Write all strings on one line.

# lines = ["First line", "Second line", "Third line"]
# with open("without_newlines.txt", "w", encoding="utf-8") as file:
#     file.writelines(lines)

# Example 2: Write each string on its own line.
# lines = ["First line\n", "Second line\n", "Third line\n"]
# with open("with_newlines.txt", "w", encoding="utf-8") as file:
#     file.writelines(lines)

with open("christchurch_sunshine.csv", encoding="utf-8") as file:
    # Read through the station information until the first blank line.
    lines = file.readlines()


with open("sunshine_output.csv", "w", encoding="utf-8") as output:
    output.write("month,day,sunshine_hours\n")
    #lines = file.readlines()

    first_row = 6 # need to check 

    for line in lines[first_row:]:
       
        if line.strip() == "":
            break
        fields = line.strip().split(",")
        
        date = fields[1]
        #month = int(date[4:6])
        #day = int(date[6:8])
        month = (date[4:6])
        day = (date[6:8])
        sunshine = float(fields[3])
        output.write(f"{month},{day},{sunshine:.3f}\n")

# Phython for loops
# names = ["Ana", "Ben", "Chen"]
# for name in names:
#     print(f"Hi {name}!")


# with open("demo_file.txt", encoding="utf-8-sig") as source:
#     lines = source.readlines()

# print("Line count:", len(lines))
# print("First line:", lines[0].strip())

#     Text-file lab tasks
#  ----------------------------

# task 01  - Print the first five lines 

# with open("demo_file.txt", encoding="utf-8-sig") as file:
#     lines = file.readlines()

# for line in lines[:5]:        
#     print(line.rstrip())

# task 02  - Count lines containing “fairy”

# fairy_count = 0

# for line in lines:
#     if "fairy" in line.lower():
#         fairy_count+=1
# summary = f"Lines containing 'fairy ':{fairy_count}"
# print(summary)

#  task 03 - Write the count to summary.txt 

# with open("summary.txt", "w", encoding="utf-8") as output:
#     output.write(summary + "\n")


# -----------------------------------------------

#   Venn diagram  examples   union / intersection /  difference

# Create two sets of names. Run union, intersection, difference and symmetric_difference.


# group_a = {"Ana", "Ben"}
# group_b = {"Ben", "Chen"}

# print(group_a.intersection(group_b))

# #union
# print(group_a.union(group_b))

# #difference
# print(group_a.difference(group_b))

# #symmetric_difference
# print(group_a.symmetric_difference(group_b))


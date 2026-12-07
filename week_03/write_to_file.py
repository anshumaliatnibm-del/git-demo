
with open("sunshine_output.csv", "w", encoding="utf-8") as output:
    output.write("month,day,sunshine_hours\n")

def write_data_line(line_w,lines_w):
    first_row = line_w

    for line in lines_w[first_row:]:
       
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

with open("christchurch_sunshine.csv", encoding="utf-8") as file:
    # Read through the station information until the first blank line.
    lines = file.readlines()

for index, line in enumerate(lines):
    if line.startswith("Station,Date"):
        first_row = index + 1
        break

index_l = first_row
for line in lines[first_row:]:
    if line.startswith("Christchurch Aero,"):
           first_row_line = index_l +1
           print('first_row_line value ',first_row_line)
           print('lines  ',lines)
           write_data_line(first_row_line,lines)

           break


temperature  = input ("Enter temperature between fahrenheit(F) and celsius(C)  ")
temp_type = temperature[:1]

#temp_type_upper = temp_type.upper()
temp_value = float(temperature[1:])

def fahrenheit(degrees_c):
    degrees_f = ((9.0 / 5.0) * degrees_c) + 32.0 
    return degrees_f

def celsius(degrees_f):
    degrees_c = (degrees_f - 32.0) / 1.8
    print('degrees_c value  ',degrees_c)
    return degrees_c

if temp_type == 'C' or temp_type == 'F' :

    if temp_type == 'F':
        degrees_f = temp_value
        temp_value_return = celsius(degrees_f)
        print(temperature,f"degrees Fahrenheit is converted to {temp_value_return:,.2f}","degrees Celsius.")
    else:
        degrees_c = temp_value
        temp_value_return = fahrenheit(degrees_c)
        print(temperature,f"degrees Celsius is converted to {temp_value_return:,.2f}","degrees Fahrenheit.")

else:
    print(f"Invalid input.Please enter the temperature with the correct 'C' or 'F' prefix")
     

    
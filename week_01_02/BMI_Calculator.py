# BMI calculator
# BMI = weight (kg) / height(m)2 1.65

weight = float(input ("Enter Weight in Kg "))
height = float(input ("Enter height in meters "))
bmi= weight/height**2

#use conditional statements to interpret the BMI score
bmi_interpret =''
#BMI < 18.5 -- Underweight
#BMI > 18.5 to 24.9 -- Normal weight
#BMT >25 to 29.9 -- Overweight
#BMI >= 30 -- Obese

if bmi < 18.5:
    bmi_interpret ='Underweight'
else:
    if bmi > 18.5 and bmi < 24.9:
        bmi_interpret ='Normal weight'
    else:
        if bmi > 25 and bmi < 29.9:
            bmi_interpret ='Overweight'
        else:
             bmi_interpret ='Obese'

print(f"The BMI is = {bmi:,.2f}"," for weight",weight,"Kg",
      f"and for height {height:.2f}","meters","\n","BMI Interpretation is ",bmi_interpret)



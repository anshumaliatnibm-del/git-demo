# Software Bug Tracking System  - Requirements
#1.	Ask the user to enter the project name, bug ID, and bug description .
#2.	Ask for the bug severity score (1–5).
#3.	Ask for the estimated hours required to fix the bug.
#4.	Ask for the developer's hourly rate.
#5.	Ask whether the bug is reproducible (yes or no).

project_name  = (input ("Enter project name : "))
bug_id = (input ("Enter bug id : "))
bug_desc  = (input ("Enter bug decsription : "))
# score is 1-5 so consider int for the input parameter 
# estimated hours required consider int for the input parameter 
severity_score = int(input ("Enter bug severity score (1–5) : "))
estimate_hour = float(input ("Enter estimated hours required to fix the bug : "))
dev_hourly_rate = float(input ("Enter developer's hourly rate : "))
bug_reproduce = str(input ("Enter Is bug reproducible (yes or no) : "))

#6.	Calculate the estimated fixing cost.
#7.	Calculate testing time as 25% of the fixing hours.
#8.	Calculate the total estimated development time and cost, including testing.

# // - integer division get the result in whole number 
#Testing time is estimated as 25% of the fixing time.

tesing_hours = estimate_hour * 25/100
dev_hours = estimate_hour 
dev_fixing_cost = dev_hours * dev_hourly_rate
testing_cost = tesing_hours * dev_hourly_rate
tot_dev_est_time = dev_hours + tesing_hours
tot_dev_est_cost =  dev_fixing_cost + testing_cost

#9.	Use comparison operators to determine whether:
#   o	The bug is critical (severity ≥ 4).
#   o	Fixing the bug requires more than 8 hours.
#   o	Total estimated cost exceeds $1,000.
#   o	The bug requires urgent attention (critical and reproducible).
#   10.	Display a formatted bug report using f-strings.


yes_choices = ['yes','y','true']
no_choices = ['no','n','false']

bug_is_critical =''
dev_time_more = ''
tot_est_cost_exceed ='' 
bug_status='' 

if severity_score >= 4:
    bug_is_critical = 'The bug is critical (severity ≥ 4) '+ "\n"
    if  bug_reproduce.lower() in yes_choices:
            bug_status ='The bug requires urgent attention (critical and reproducible)' +"\n"   

  #  print(" The bug is critical (severity ≥ 4) " )

if tot_dev_est_time > 8:
  #  print("Fixing the bug requires more than 8 hours")
  dev_time_more = 'Fixing the bug requires more than 8 hours' +"\n"


if tot_dev_est_cost > 1000:
    tot_est_cost_exceed = 'Total estimated cost exceeds $1,000'+ "\n"
 

#print(f"The BMI is = {bmi:,.2f}"," for weight ",weight," and for height",height)
#print("                 Bug report\n", "               -----------\n","project name is  : ",project_name)
#print(" bug id   :",bug_id, "description   : ",bug_desc)
#print(bug_is_critical,dev_time_more,tot_est_cost_exceed,bug_status,sep="\n")


print(f"                 Bug report\n                 -----------"+"\n","project name is  : " ,project_name,"\n",
      "bug id   :",bug_id,"\n", "description   : ",bug_desc,
      "\n","\n",bug_is_critical,dev_time_more,tot_est_cost_exceed,bug_status)
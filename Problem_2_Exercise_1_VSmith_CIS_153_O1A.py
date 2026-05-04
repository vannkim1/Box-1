
#####################################################################
#
# Vanna Smith
# Assignment Problem #2
# Exercise #1: Write a program that computes the hours worked above 40hrs. for the employees by 1.5 times.
# 
# Enter Hours: 45
# Enter Rate: 10
# Pay: 475.0
#
# 
######################################################################


prompt_hours = 'Enter your hours worked.\n' # creating the prompt for user input to store in the variable prompt_hours 
hours = input(prompt_hours) # Assigning the value stored from input variable 'prompt_name' into new variable 'hours'
prompt_rate = 'Enter your rate.\n' # creating the prompt for user input to store in the variable prompt_rate
rate = input(prompt_rate) # Assigning the value stored from input variable 'prompt_name' into new variable 'rate'

hours = float(hours) # assigning the variable hours to 'float' value type
rate = float(rate) # assigning the variable rate to 'float' value type

if hours == 40.0:
    
    float(hoursover) # assiging the variable hoursover to 'int' value type
    float(regpay) # assiging the variable regpay to 'int' value type
    float(newhoursover) # assiging the variable regpay to 'int' value type
    float(pay) # assiging the variable pay to 'int' value type
    
    pay = hours * rate # calculating the payrate and assining it to variable 'pay'
    print(pay) #print value stored in variable 'pay' 

else:
    hoursover = hours - 40.0  # assigns calculation for overtime pay to variable 'hoursover'
    regpay = 40.0 * rate # assigns calculations for regular pay rate to variable 'regpay'
    newhoursover = 1.5 * (hoursover * rate) #assigns calculation for new overtime rate to variable 'newhoursover'
    pay = newhoursover + regpay # over time pay assigned and calculated to variable 'pay'
    print(pay) # print value stored in variable 'pay'
    


#End













#####################################################################
#
# Vanna Smith
# Assignment Problem #2
# Exercise #2:Write a program that computes the hours worked above 40hrs. for the employees by 1.5 times.
# 
#
# 
######################################################################

prompt_rate = 'What is your payrate?\n' # creating the prompt for user input to store in the variable prompt_rate
rate = input(prompt_rate) # Assigning the value stored from input variable 'prompt_rate' into new variable 'rate'
prompt_hours = 'What is your hours worked?\n' # creating the prompt for user input to store in the variable prompt_hours
hours = input(prompt_hours) # Assigning the value stored from input variable 'prompt_hours' into new variable 'hours'

hours = int(hours) # assigning the variable hours to 'int' value type
rate = int(rate) # assiging the variable rate to 'int' value type

pay = hours * rate # calculating the payrate and assining it to variable 'pay'
print(pay) #print value stored in variable 'pay' 



#End












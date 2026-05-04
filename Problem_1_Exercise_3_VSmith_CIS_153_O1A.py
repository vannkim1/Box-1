
#####################################################################
#
# Vanna Smith
# Assignment Problem #1
# Exercise #3: Write a program that uses a prompt for user input for their payrate and hours worked. Then using that input to calculate the grosspay.
# 
# Enter Hours: 35
# Enter Rate: 2.75
# Pay: 96.25
#
# 
######################################################################

#Enter Hours: 35
#Enter Rate: 2.75
#Pay: 96.25

prompt_hours = 'How many hours did you work?\n' # creating the prompt for user input to store in the variable prompt_hours 
hours = input(prompt_hours) # Assigning the value stored from input variable 'prompt_name' into new variable 'hours'

prompt_rate = 'What is your payrate?\n' # creating the prompt for user input to store in the variable prompt_rate
rate = input(prompt_rate) # Assigning the value stored from input variable 'prompt_name' into new variable 'rate'

hours = int(hours) # assigning the variable hours to 'int' value type
rate = int(rate) # assiging the variable rate to 'int' value type

pay = hours * rate # calculating the payrate and assining it to variable 'pay'
print(pay) #print value stored in variable 'pay' 



#End













#####################################################################
#
# Vanna Smith
# Assignment Problem #2
# Exercise #2: Rewrite a program using try and except so the program can print numeric input and prints a message for non-numeric input and exit program.
#
# Sample program messages for errors:
#
#  How many hours did you work?
#   20
#  What is your payrate?
#   nine
#  Error, please enter a number.
#
#  How many hours did you work?
#    forty
#  Error, please enter a number.
#
#
# 
######################################################################

#Prompt Hours:

###############

prompt_hours = input('How many hours did you work?\n') # creating the prompt for user input to store in the variable prompt_hours 
     
try: # try statement block will execute the sequences of statements. Will skip except block if no errors
    hours = int(prompt_hours) # Assigning the value stored from input variable 'prompt_name' into new variable 'hours'
      
except: # except statement block will execute if there is an error from the try statement block.
    print('Error, please enter a number.') # Prints the error message 'Error, please enter a number'.

#Prompt Rate:
    
###############
    
prompt_rate = input('What is your payrate?\n') # creating the prompt for user input to store in the variable prompt_rate
 
try: # try statement block will execute the sequences of statements. Will skip except block if no errors
    rate = int(prompt_rate) # Assigning the value stored from input variable 'prompt_name' into new variable 'rate'
    
    pay = hours * rate # sets variable pay to calculate the hours times rate to get the gross pay
    print(pay) # prints the value stored in variable pay to thr screen

except: # except statement block will execute if there is an error from the try statement block.
    print('Error, please enter a number.') # Prints the error message 'Error, please enter a number'.
   
#End












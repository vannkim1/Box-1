#####################################################################
#
# Vanna Smith
# Assignment Problem #3
#Exercise Chapter 4 blackboard assignment #1: Write a program that meets the following specifications:
# 
#
#
#     1. Define a function called print_greeting. The function has one parameter, a name. When the funciton runs it prints "greetings" and the user's name
#     2. Define a function with a descriptive name that takes one parameter, an age, and returns True if the user is at least 18 years old and false otherwise.
#     3. Define a function called "main" that creates 2 appropriately named variables, one for a username and one for an age. This function prompts the user for the information, uses input to store the values provided into the variables you created. Use the name variable to call the print_greeting function. Then use the age to call the age function you created. Store the results of the function call in a variable named is_age_valid. If is_age_valid is true, print "valid age" otherwise print "invalid age"
#     4. Do not use any global variables
# 
#
######################################################################

#defining the function 'print_greeting' for user input and greeting in the next lines
def print_greeting(name):
    
    print('Hello', name) #prints the script 'Hello' and uses input for the user's name
    return name # returns the variable name from user input

#defining the function 'your_age' for user input for their age and conditionals in the next lines    
def your_age(age):
        
    if age >= 18: #if statement that has parameters for age conditionals greater than or equal to 18 in the next lines
        print('valid age') # prints the script "valid age' for conditional being true
        return True # returns the value True if condition is true
    else: # else if statement for conditional false
        print('invalid age') # prints 'invalid age' if the conditional in the if statement is false
        return False #returns the value of False if condition is false

#defining the main function of the program for user input and program outputs
def main():
       
    prompt_name = input ('What is your name?\n') # prompts for the user to enter their name and stored in the variable
    prompt_age = input ('What is your age?\n') # prompts for the user to enter their age and stored in the variable
    
    name = prompt_name # variable name set to equal the input variable prompt_name for later use
    age = int(prompt_age) # variable age set to equal the input variable integer, prompt_age for later use
    
    print_greeting(name) # calling function print_greeting
    is_age_valid = your_age(age) #setting the variable is_age_valid to the return of true or false in function your_age
    
    print(age,'yrs old:', is_age_valid) # print value stored in age and return value from variable is_age_valid
    
    
main() # calls and executes lines in the main function block  
   
    
    
#End
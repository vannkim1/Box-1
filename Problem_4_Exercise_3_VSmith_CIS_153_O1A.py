##########################################################################################
#
# Vanna Smith
# Exercise #4 - Assignment #3:
# Chapter 5
# Exercise 3 blackboard: Write a program with a function called validated_age, no parameters and returns an integer.
#                        The function will prompt the user for their age and validate their age to be between 0-150 yrs.
#                        Define a function called main. It should print a welcome message and call the function validate_age.
#                        Print out the age and call the main function.
#
#
# 
#
# ########################################################################################



def validated_age(): #defining the variable validated_age to validate the user age 
    
    while True: #while statement for a condtional loop to execute when parameters are true 
        
        check_age = int(input('Enter age:\n')) #sets the variable check_age to user input 'Enter age:' with value as integer type and line break
        age = int(check_age) #assigns the variable age to integer type equal to the variable check_age
        
        if check_age < 150 and check_age > 0: #if statement with conditional paramters checking the value of variable check_age to be between 0-150. Lines below will execute if true.
            print('Valid age') #prints 'Valid age'
            print(age) #prints value stored in variable 'age'
            break #exits program
        
        else: #else statement for if/else conditional when parameters are false else block will execute
            print('Invalid age') #prints 'Invalid age'
   
    
def main(): #defines the function 'main' for the main program
    
    print('Welcome') #prints 'Welcome'
    validated_age() #calls the function validated_age for execution
   
    
main() #call the main program for execution


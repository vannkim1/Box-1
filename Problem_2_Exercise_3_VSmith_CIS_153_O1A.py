#####################################################################
#
# Vanna Smith
# Assignment Problem #2
# Exercise #3: Write a program that prompts the user for a score between 0.0 and 1.0. Print an error message if it is out of range. Otherwise print a the score with the corresponding grade from the table:
#
#      Score   Grade
#     >= 0.9     A
#     >= 0.8     B
#     >= 0.7     C
#     >= 0.6     D
#      < 0.6     F
#
#  Program sample prompts:
#
#   Enter score: 0.95
#   A
#
#   Enter score: perfect
#   Bad score
#
#   Enter score: 10.0
#   Bad score
#
#   Enter score: 0.75
#   C
#
#   Enter score: 0.5
#   F
#
######################################################################

#Prompt Score:

prompt_score = input('Enter your score between 0.0 and 1.0.\n') # creating the prompt for user input to store in the variable prompt_score 
    

try: # try statement block will execute the sequences of statements. Will skip except block if no errors
    
    score = float(prompt_score) # Assigning the value stored from input variable 'prompt_score' into new variable score
    
    if score <= 1.0 and score >= 0.9: # if statement with conditional of variable input score less than or equal to 
        print('A') # prints condition if statement when conditional is true
    else: #statement for conditionals
        
        if score <= 0.89 and score >= 0.8: # if statement with conditional of variable input score less than or equal to
            print('B') # prints condition if statement when conditional is true
        else: #else statement for conditionals
            
            if score <= 0.79 and score >= 0.61: # if statement with conditional of variable input score less than or equal to
                print('C') # prints condition if statement when conditional is true
            else: #else statement for conditionals
                
                if score <= 0.6 and score >= 0.0: # if statement with conditional of variable input score less than or equal to
                    print('F') # prints condition if statement when conditional is true
                else: #else statement for conditionals
                                                
                    if score >= 1.1: # if statement with conditional of variable input score greater than or equal to
                        print('Bad score') # prints condition if statement when conditional is true


except: # except statement block will execute if there is an error from the try statement block. 
    print('Bad score') # Prints the error message 'Bad score'.
 
#End




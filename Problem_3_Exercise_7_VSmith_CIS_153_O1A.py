
#####################################################################
#
# Vanna Smith
# Assignment Problem #3
#Exercise 7: Rewrite the grade program using the function computescore and return the grade as a string. Include any error messages if score entered is 
#            outside of parameters for scoring below.
#
#
# Sample grade scoring:
#
#             Score Grade 
#         >=   0.9    A
#         >=   0.8    B
#         >=   0.7    C
#         >=   0.6    D
#         <    0.6    F
#
# Sample score for input to check program:
#
#           Enter score: 0.95
#           A
#           Enter score: perfect
#           Bad score
#           Enter score: 10.0
#           Bad score
#           Enter score: 0.75
#           C
#           Enter score: 0.5
#           F
#  Run the program with various inputs to test the program.
# 
#
######################################################################


# defining the function compute_score    
def compute_score(score):
    
    try: # try statement block will execute the sequences of statements. Will skip except block if no errors
        
        score = float(score) # assigns the variable score with the value of score as a float or decimal number
        
        if score <= 1.0 and score >= 0.9: # if statement with conditional of variable input score less than or equal to 
            return ('A') # returns string 'A', when if statement conditional is true
        else: #else statement for conditionals
        
            if score <= 0.89 and score >= 0.8: # if statement with conditional of variable input score less than or equal to
                return ('B') # returns string 'B', when if statement conditional is true
            else: #else statement for conditionals
            
                if score <= 0.79 and score >= 0.61: # if statement with conditional of variable input score less than or equal to
                    return ('C') # returns string 'C', when if statement conditional is true
                else: #else statement for conditionals
                    
                    if score <= 0.6 and score >= 0.6: # if statement with conditional of variable input score less than or equal to
                        return ('D') # returns string 'D', when if statement conditional is true                         
                    else: #else statement for conditionals
                        
                        if score <= 0.59 and score >= 0.0: # if statement with conditional of variable input score less than or equal to
                            return ('F') # returns string 'F', when if statement conditional is true                                                                 
                        else: #else statement for conditionals                           
                            return('Not valid score. Enter score between 0.0 - 1.0.') #returns error message for all other numeric values
                            
    except: # except statement block will execute if there is an error from the try statement block. 
            return('Bad score') # returns the error message for other values outside of numbers.

# defining the function main 
def main():
    
    prompt = input('Enter your score between 0.0 and 1.0:\n') # creating the prompt for user input to store in the variable prompt_score  
    score = prompt # assigning variable 'score' to the value stored in variable input 'prompt'

    grade = compute_score(score) # assigning variable 'grade' with stored value in function 'compute_score(score)
    print('Your score is: ', grade) # prints 'Your score is: ' with stored value from variable 'grade'


main()# excute and calls function block 'main'


#End






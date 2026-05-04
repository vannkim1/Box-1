######################################################################################################
#
# Vanna Smith
# Chapter 6 - Assignment #5:
#
# Exercise #2 - blackboard:  Write a function that takes 2 strings in the parameters. The function should create a new string. It should append the
#                            second string to the first string. The new string should be returned in the function. Use a main function to test the
#                            function.
#
#
#                  Example: if the passed strings are "hello" and "world" the result should be "worldhello"
#
#
#
#
#######################################################################################################


word1 = input('What is the first string?\n') #sets the variable 'word1' to the input for the first string 'What is the first string?'
word2 = input('What is the second string?\n') #sets the variable 'word2' to the input for the second string ' What is the second string?'


#defines the function append_strings for the input of two strings with parameters for later use
def append_strings(word1, word2): 
     
    new_string = word2 + word1 # sets variable 'new_string' with the input of two strings 'word2' and 'word1' for later use
    print(new_string) #prints the value of the 'new_string to the screen
    return new_string #returns the value for new_string
    
#defines the function main to call the function append_strings with parameters for string inputs    
def main(word1, word2):
    
    append_strings(word1, word2) #calls the function append_strings for later execution when main function is called 
    
    
main(word1, word2) #calls the main function and executes with two parameter values 

   
  
    
    
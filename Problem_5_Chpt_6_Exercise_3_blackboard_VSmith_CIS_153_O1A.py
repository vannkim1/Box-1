######################################################################################################
#
# Vanna Smith
# Chapter 6 - Assignment #5
#
# Exercise #3 blackboard: 3. Write a function that takes a string and a character to target as input. The function should return number
#                            of times the character shows up in the string. Upper and lowercase are ignored. Write a main program to test
#                            test the function.
#
#                Example: functions gets the string "GOOD show" and the letter o, the result should be 3
#
#
#                  
#                                Enter string: GOOD show
#                                Enter character to find: o
#                                There are 3 characters in the search.               
#
#
#
#
#
#######################################################################################################



#defines the function test
def test_string():
    string_name = input('Enter string: ') #assigns input to the variable 'string_name' for user input
    string_name = string_name.casefold() #sets the string_name to method 'casefold' for the string input to not be case sensitive
    
    choose_character = input('Enter character to find: ') #assigns input to the variable 'choose character' for user input
    choose_character = choose_character.casefold() #sets the 'choose_character' to method 'casefold' for the string input to not be case sensitive
    
    
    count = 0 #sets variable count to 0 to start count
    for letter in string_name: #for statement setting parameters for variable letter in string_name 
        if letter == choose_character: #if statement setting conditions for letter equal to choose_character execute if true
            count = count + 1 # execute count + 1 if statement is true for count of character choosen by user
    print('There are', count,'characters in the search.') #prints the count of characters found on the screen
        
        
#defines the main function to execute test_string function
def main():
    test_string() #calls the test_string function for later use
    
    
    
main() #calls and executes the main function



#End


######################################################################################################
#
# Vanna Smith
# Chapter 6 Problem #5
#
# Exercise #1: Write a while loop starts at the last character and goes backwards to the first character of the string. Printing the letters backwards on a new line.
#
#
#
#
#
#######################################################################################################


index = 0 #assigning the variable 'index' for 0 to start a count for the loop 
fruit = 'banana' #assinging the variable 'fruit' with the string value 'banana'

while index < len(fruit): #while loop statement for the condition that the variable 'index' is less than the len of variable value 'fruit' then execute the loop. Which is always true because the index is 0 and variable 'fruit is going up in value. Will need a break to end loop.
    
    length = len(fruit)
 #assigns the variable 'length' with the built-in function 'len' which returns the number of characters of a string. The variable 'length' is set equal to the value len of the variable 'fruit'.
    last = fruit[length-1]
 #assigns the variable 'last' with the length of the variable 'fruit' minus 1 to get the last character of the string
    next_1 = fruit[length-2]
 #assigns the variable 'next_1' with the length of the variable 'fruit' minus 2 to get the 2ndlast character of the string
    next_2 = fruit[length-3]
 #assigns the variable 'next_2' with the length of the variable 'fruit' minus 3 to get the 3rd to last character of the string
    next_3 = fruit[length-4]
 #assigns the variable 'next_3' with the length of the variable 'fruit' minus 4 to get the 4th to last character of the string
    next_4 = fruit[length-5]
 #assigns the variable 'next_4' with the length of the variable 'fruit' minus 5 to get the 5th to last character of the string
    next_5 = fruit[length-6]
 #assigns the variable 'next_5' with the length of the variable 'fruit' minus 6 to get the 6th to last character of the string
    
    
    print('\n',last,'\n',next_1,'\n', next_2,'\n', next_3,'\n', next_4,'\n', next_5) #prints the variable values in 'next_1-5' with a line break on screen
    break

    
    











######################################################################################################
#
# Vanna Smith
# Chapter 8- Assignment #6:
#
# Exercise 6:  Rewrite the program for the list of numbers that prints out the min and max and ends when the user enters 'done'.
#              Write the program to store the input numbers in a list and then use the min() and max() functions to get the minimum and maximum
#              numbers after the loop is done.
#
#
#   Example:
#              
#              Enter a number: 6
#              Enter a number: 2
#              Enter a number: 9
#              Enter a number: 3
#              Enter a number: 5
#              Enter a number: done
#              Maximum: 9.0
#              Minimum: 2.0
#
#
#
#######################################################################################################


numlist = list() #assigning variable numlist to value of a list - list()

while (True): #while loop execute if condontional is true
    
    number_input = input('Enter a number: ') #variable number_input set to input 'Enter a number: ' from user for list
    if number_input == 'done': #if statement for conditional true when number_input is equal to 'done' to break
        break #ends program
    number = float(number_input) #variable number set to float for value of number_input
    numlist.append(number) #adding number to numlist to the end of current values if any

print(max(numlist)) #max function to get the maximum value
print(min(numlist)) #min funciton to get the minimum value

#End











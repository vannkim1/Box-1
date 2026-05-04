######################################################################################################
#
# Vanna Smith
# Chapter 6 - Assignment #5:
# 
#
# Exercise #1 - blackboard: Write a program that prompts the user for their first name. The input will be used to create a new string made from the
#                           first, middle, and last character of the user name. The middle is string length divided by 2 using integer division.
#
#                  Example: if the user enter michael, the result would be mhl
#
#
#
#              
#
#######################################################################################################


first_name = input('What is your first name\n') #assigns the variable for user input to get the user's first name
fname = first_name #sets variable 'fname' equal to value in variable user input 'first_name' for later use


length = len(fname) #sets variable 'length' to the method 'len' to get the length of the string for later use
first = fname[0] # sets the variable 'first' parsing the first character in the string of the input

middle_letter = fname[length//2] #sets the variable 'middle_letter to get the middle character of the input string 'fname'
middle = middle_letter #sets value in middle_letter to variable 'middle' for later use


last_letter = fname[length-1] #sets the variable 'middle_letter to get the middle character of the input string 'fname'
last_letter = last_letter #sets value in last_letter to variable 'middle' for later use


print(first, middle, last_letter) #prints the values from the first, middle_letter, and, last_letter


#end







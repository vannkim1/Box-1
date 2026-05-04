######################################################################################################
#
# Vanna Smith
# Chapter 11- Assignment #7:
#
# Exercise 2: Write a program to look for lines of the form:
#                New Revision: 39772
#
#          Extract the number from each of the lines using a regular expression
#          and the findall() method. Compute the average of the numbers and
#          print out the average as an integer.
#
#
#          Enter file:mbox.txt
#          38549
#
#          Enter file:mbox-short.txt
#          39756
#
#
#######################################################################################################


import re #built-in library for re

file_input = input('Enter file: ') #user input for file-used in dictionary
file_read = open(file_input) #open file to read


pattern = '^New Revision: ([0-9]+)' #assigning variable pattern for match criteria-later use

new = [] #new list set for later use

for line in file_read: #for loop for line in file_read
    line = line.rstrip() #assign variable line to strip right of value to parse word
    match = re.findall(pattern, line) #assigning variable match to re.findall method for extracting match in line
    if len(match) > 0: #conditional if statement for length of match greater than 0 will be executed when true
        num = int(match[0]) #assigning variable num to integer match[0] for new list
        new.append(num) #appending num to new list
        

avg = int(sum(new)/len(new)) #formulate the average of the numbers
print(avg) #printing average

#end









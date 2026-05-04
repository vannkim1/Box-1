######################################################################################################
#
# Vanna Smith
# Chapter 11- Assignment #7:
#
# Exercise 1: Write a simple program to simulate the operation of the grep command on Unix. Ask the user to enter a regular expression and count the number
#             of lines that matched the regular expression:
#             $ python grep.py
#
#             Enter a regular expression: ^Author
#             mbox.txt had 1798 lines that matched ^Author
#
#             $ python grep.py
#             Enter a regular expression: ^Xmbox.txt had 14368 lines that matched ^X-
#
#             $ python grep.py
#             Enter a regular expression: java$
#             mbox.txt had 4175 lines that matched java$
#
#######################################################################################################



import re #import built-in library re to use findall

file_retrieve = open('mbox.txt') #user input for file-used in dictionary
file_read = file_retrieve.read() #open file to read
user_reinput = input('Enter a regular expression: ') #user input for regular expression/grep search


count = 0 #count set to 0 for iteration
newlist = [] #assigning list
for line in file_read: #for loop for line in file_read
    line = line.rstrip() #strip on the right of line value to parse word
    match = re.findall(user_reinput, line) #variable for match parse usinf re.findall from user input 
    count = count + 1 #count iteration adding 1 to count
    if len(match) >0: #if statement for length of value match greater than 0 to execute while true
        new = (match[0]) #assigning variable new with value match[]
        newlist.append(new) #append variable new value to newlist
        

print('mbox.txt had', count,'lines that matched', user_reinput) #print count and user input to display



#end













######################################################################################################
#
# Vanna Smith
#
# Chapter 7 - Assignment #5:
# 
#    Exercise 2: Write a program to prompt for a file name, and then read through
#                the file and look for lines of the form:
#                X-DSPAM-Confidence: 0.8475
#                When you encounter a line that starts with “X-DSPAM-Confidence:” pull apart
#                the line to extract the floating-point number on the line. Count these lines and
#                then compute the total of the spam confidence values from these lines. When you
#                reach the end of the file, print out the average spam confidence.
#                90 CHAPTER 7. FILES
#                Enter the file name: mbox.txt
#                Average spam confidence: 0.894128046745
#                Enter the file name: mbox-short.txt
#                Average spam confidence: 0.750718518519
#                Test your file on the mbox.txt and mbox-short.txt files.
#
#
#
#
#
#######################################################################################################

#*******************************************File Count****************************************

file_retrieve = input('Enter file name: ')
fname = file_retrieve

count = 0 #sets the count to 0
for line in file_retrieve: # for statement sets variable line in file_retrieve to conditional
    if line.startswith('X-DSPAM-Confidence:'): #if statement variable line using method startswith to find 'X-DSPAM-Confidence:'
        count = count + 1  #sets increment for count for 'X-DSPAM-Confidence:' occurances in each line
print('There were', count, 'spam confidence lines in', fname) #prints the count total
        
string_line = 'X-DSPAM-Confidence: 0.8475' #assigns the variable 'string_line with the string 'X-DSPAM-Confidence: 0.8475' for later use


lookfor_colon = string_line.find(' ') #sets the variable lookfor_colon to find the space after the colon using the 'find' method for later use

space_end = len(string_line) #sets the variable 'space_end' with the length value of 'string_line' for later use


line_retrieve = string_line[lookfor_colon + 1 : space_end] #assigns the variable 'line_retrieve, parsing the space after the colon and the length of the string

line_retrieve = (line_retrieve) #setting the value of the portion that was parsed or sliced to be a float type

print(line_retrieve) #prints the portion that was parsed from the value of 'line_retrieve'
        
print('There were', count, 'spam confidence lines in', file_retrieve)
       
#*********************************Parsing value after colon***************************************

try: #try statement for exceptions
    file_retrieve = open(fname) #setting file_retrieve to open the file input in fname in try block
except: #try except block for any errors
    print('File cannot be opened:', fname) #prints when try and except block are true
    exit() #exits program when try and except block is executed
    

        
average = float(line_retrieve/count)        


#*********************************Average of Spam Files***********************************************



print('The average spam confidence lines are ', average)


#End
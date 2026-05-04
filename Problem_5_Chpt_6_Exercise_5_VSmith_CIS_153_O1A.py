######################################################################################################
#
# Vanna Smith
# Chapter 6 - Assignment #5:
#
# Exercise 5: Write a program that uses string slicing to extract a portion of a string after the colon character.
#             Use the float function tp convert the extracted string into a floating point number.
#  
#   Code sample to extract from:
#
#             str = 'X-DSPAM-Confidence: 0.8475'
#
#
#######################################################################################################


string_line = 'X-DSPAM-Confidence: 0.8475' #assigns the variable 'string_line with the string 'X-DSPAM-Confidence: 0.8475' for later use


lookfor_colon = string_line.find(' ') #sets the variable lookfor_colon to find the space after the colon using the 'find' method for later use

space_end = len(string_line) #sets the variable 'space_end' with the length value of 'string_line' for later use


line_retrieve = string_line[lookfor_colon + 1 : space_end] #assigns the variable 'line_retrieve, parsing the space after the colon and the length of the string
line_retrieve = float(line_retrieve) #setting the value of the portion that was parsed or sliced to be a float type


print(line_retrieve) #prints the portion that was parsed from the value of 'line_retrieve'
    

#End


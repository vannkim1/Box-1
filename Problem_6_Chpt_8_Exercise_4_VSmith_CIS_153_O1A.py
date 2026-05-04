######################################################################################################
#
# Vanna Smith
# Chapter 8- Assignment #6:
#
# Exercise 4: Write a program to that finds all unique words in a file.
#
#
#
#  For reference:
#
#              -download a copy of the file www.py4e.com/code3/romeo.txt.
#              -Create a list of unique words, which will contain the final result.
#              -Write a program to open the file romeo.txt and read it line by line.
#              -For each line, split the line into a list of words using the split function.
#              -For each word, check to see if the word is:
#                -already in the list of unique words.
#
#                -If the word is not in the list of unique words,
#                  -add it to the list. When the program completes,
#                  -sort and print the list of unique words in alphabetical order.
#
#         Sample:
#
#              Enter file: romeo.txt
#              ['Arise', 'But', 'It', 'Juliet', 'Who', 'already',
#              'and', 'breaks', 'east', 'envious', 'fair', 'grief',
#              'is', 'kill', 'light', 'moon', 'pale', 'sick', 'soft',
#              'sun', 'the', 'through', 'what', 'window',
#              'with', 'yonder']
#        Original:
#
#               But soft what light through yonder window breaks
#               It is the east and Juliet is the sun
#               Arise fair sun and kill the envious moon
#               Who is already sick and pale with grief
#
#######################################################################################################

file_retrieve = input('Enter a file name: ') #assign file_retrieve for user input 'Enter a file name: ' to get a file name
file_open = open(file_retrieve)#assigns variable - opens file in file_retrieve input
fname = file_open.read() #assigns variable  - reads file in file_open 

for words in fname: #for loop words in fname conditional will execute while true
    words = fname.rstrip('\n') #strips the 'next paragraph' on the right of the word or element of a list if any
    words = words.split() #splits the elements or words of a list
        
    word = set(words) #changes list to a set to output unique words getting rid of duplicate words
        
    print(sorted(word)) #sorted method to sort the list of words in order 
    break #ends program

#End


    
  
    
    











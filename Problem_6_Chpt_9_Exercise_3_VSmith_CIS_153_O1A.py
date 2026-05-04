######################################################################################################
#
# Vanna Smith
# Chapter 9- Assignment #6:
#
# Exercise 3: Write a program to read through a mail log, build a histogram using
#             a dictionary to count how many messages have come from each email address, and
#             print the dictionary.
#
#
#
#
#              Enter file name: mbox-short.txt
#              {'gopal.ramasammycook@gmail.com': 1, 'louis@media.berkeley.edu': 3,
#              'cwen@iupui.edu': 5, 'antranig@caret.cam.ac.uk': 1,
#              'rjlowe@iupui.edu': 2, 'gsilver@umich.edu': 3,
#              'david.horwitz@uct.ac.za': 4, 'wagnermr@iupui.edu': 1,
#              'zqian@umich.edu': 4, 'stephen.marquard@uct.ac.za': 2,
#              'ray@media.berkeley.edu': 1}
#
#
#
#####################################################################################################################

file_retrieve = input('Enter a file name: ') #assign file_retrieve for user input 'Enter a file name: ' to get a file name
fname = open(file_retrieve)

count = 0 #sets the count to 0 for iteration    

histagram = dict()
for line in fname:
    if line.startswith('From '): #if statement variable line using method startswith to find 'From '
        count = count + 1  #sets increment for count for 'From ' occurances in each line 
        line = line.rstrip() #takes out whitespace from the right of each element in line
        
        if not line.startswith('From '): continue #if conditional for line startswith 'From not starting with 'From' to be true than conintue to next lines otherwise skip
        word = line.split() #assigning recieved to line splitting each element or word from the default space

        line = line.rstrip() #strips elements or words on the right of unwanted character
        word = line.split() #splits list into seperate elements
        words = word[1] #sets words to value in list element word[1] from count and parsing to get the email 'from'
    for word in words: #
        histagram[words] = histagram.get(words,0) + 1 #assigns dict() to use method get to get words for histagram set to zero - if more are counted then add 1 for the count
        


largest = -1 #variable largest set to -1 for count
new_word = None #variable set to value None for count
for word_x, value in histagram.items(): #for loop to execute if conditional variable items are in a histagram
    if value > largest: #if satement for conditionals value greater than largest to execute when true
        largest = value #variable to hold value of maximum count
        new_word = word_x #keep tract of word

print(histagram) #print value of words and count on the screen












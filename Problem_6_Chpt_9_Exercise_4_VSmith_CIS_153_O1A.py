######################################################################################################
#
# Vanna Smith
# Chapter 9- Assignment #6:
#
# Exercise 4: Add code to the above program to figure out who has the most
#             messages in the file. After all the data has been read and the dictionary has
#             been created, look through the dictionary using a maximum loop (see Chapter 5:
#             Maximum and minimum loops) to find who has the most messages and print how
#             many messages the person has.
#
#
#
#
#              Enter a file name: mbox-short.txt
#              cwen@iupui.edu 5
#
#              Enter a file name: mbox.txt
#              zqian@umich.edu 195
#
#
#
#######################################################################################################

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

print(histagram,'\n', new_word, largest) #print value of words and count on the screen









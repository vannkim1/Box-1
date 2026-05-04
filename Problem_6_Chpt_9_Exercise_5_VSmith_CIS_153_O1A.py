######################################################################################################
#
# Vanna Smith
# Chapter 9- Assignment #6:
#
# Exercise 5: This program records the domain name (instead of the address) where
#             the message was sent from instead of who the mail came from (i.e., the whole email
#             address). At the end of the program, print out the contents of your dictionary.
#
#
#             python schoolcount.py
#             Enter a file name: mbox-short.txt
#             {'media.berkeley.edu': 4, 'uct.ac.za': 6, 'umich.edu': 7,
#             'gmail.com': 1, 'caret.cam.ac.uk': 1, 'iupui.edu': 8}
#
#
#
#
#######################################################################################################


file_retrieve = input('Enter a file name: ') #assign file_retrieve for user input 'Enter a file name: ' to get a file name
fname = open(file_retrieve)

count = 0 #sets the count to 0 for iteration    

histagram = dict()
for line in fname:
    if line.find('@ '): #if statement variable line using method startswith to find 'From '
        count = count + 1  #sets increment for count for 'From ' occurances in each line 
        line = line.rstrip() #takes out whitespace from the right of each element in line
        
        if not line.find('@ '): continue #if conditional for line startswith 'From not starting with 'From' to be true than conintue to next lines otherwise skip
        word = line.split() #assigning recieved to line splitting each element or word from the default space

        line = line.rstrip() #strips elements or words on the right of unwanted character
        words = line.split() #splits list into seperate elements
        words = words[0] #sets words to value in list element word[1] count and parsing to get the email address '@ '
        print(words)
    for word in words: #
        histagram[word] = histagram.get(word,0) + 1 #assigns dict() to use method get to get words for histagram set to zero - if more are counted then add 1 for the count
        


largest = -1 #variable largest set to -1 for count
new_word = None #variable set to value None for count
for word_x, value in histagram.items(): #for loop to execute if conditional variable items are in a histagram
    if value > largest: #if satement for conditionals value greater than largest to execute when true
        largest = value #variable to hold value of maximum count
        new_word = word_x #keep tract of word

print(histagram) #print value of words and count on the screen











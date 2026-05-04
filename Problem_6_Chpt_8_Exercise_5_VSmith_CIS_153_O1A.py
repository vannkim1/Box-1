######################################################################################################
#
# Vanna Smith
# Chapter 8- Assignment #6:
#
# Exercise 5:  Write a program to find the From line just displaying who the email is from. With a count at the end.
#
#
#  For reference:
#
#              MBOX (mail box) is a popular file format to store and share a collection of emails.
#              This was used by early email servers and desktop apps. Without getting into too
#              many details, MBOX is a text file, which stores emails consecutively. Emails are
#              separated by a special line which starts with From (notice the space). Importantly,
#              lines starting with From: (notice the colon) describes the email itself and does not
#              act as a separator. Imagine you wrote a minimalist email app, that lists the email
#              of the senders in the user’s Inbox and counts the number of emails.
#              Write a program to read through the mail box data and when you find line that
#              starts with “From”, you will split the line into words using the split function. We
#              are interested in who sent the message, which is the second word on the From line.
#              From stephen.marquard@uct.ac.za Sat Jan 5 09:14:16 2008
#              You will parse the From line and print out the second word for each From line,
#              then you will also count the number of From (not From:) lines and print out a
#              count at the end.
#
#
#    Sample:
#
#              This is a good sample output with a few lines removed:
#
#              python fromcount.py
#              Enter a file name: mbox-short.txt
#              stephen.marquard@uct.ac.za
#              louis@media.berkeley.edu
#              zqian@umich.edu
#              [...some output removed...]
#              ray@media.berkeley.edu
#              cwen@iupui.edu
#              cwen@iupui.edu
#              cwen@iupui.edu
#              There were 27 lines in the file with From as the first word
#
#
#######################################################################################################

file_retrieve = input('Enter a file name: ') #assign file_retrieve for user input 'Enter a file name: ' to get a file name
fname = file_retrieve #assign fname with the file name value in file_retrieve for later use
try: #try statement for exceptions
    fname = open(file_retrieve) #setting file_retrieve to open the file input in fname in try block for errors
except: #try except block for any errors
    print('File cannot be opened:', file_retrieve) #prints when try and except block are true
    exit() #exits program when try and except block is executed
    
    
count = 0 #sets the count to 0 for iteration
for line in fname: # for statement sets variable line in file_retrieve to conditional loop
    if line.startswith('From '): #if statement variable line using method startswith to find 'From '
        count = count + 1  #sets increment for count for 'From ' occurances in each line 
        line = line.rstrip() #takes out whitespace from the right of each element in line
        if not line.startswith('From '): continue #if conditional for line startswith 'From not starting with 'From' to be true than conintue to next lines otherwise skip
        recieved = line.split() #assigning recieved to line splitting each element or word from the default space
        print(recieved[1]) #prints the element 1 from recieved


print('There were', count, 'lines in the file with From as the first word') #prints the line 'there were, count-value, 'lines in the file with From as the first word'
       
#*********************************Parsing value after colon***************************************


    
#End











######################################################################################################
#
# Vanna Smith
# Chapter 10- Assignment #7:
#
# Exercise 1: Revise a previous program as follows: Read and parse the “From”
#             lines and pull out the addresses from the line. Count the number of messages from
#             each person using a dictionary.
#             After all the data has been read, print the person with the most commits by
#             creating a list of (count, email) tuples from the dictionary. Then sort the list in
#             reverse order and print out the person who has the most commits.
#
#
#          Sample Line:
#          From stephen.marquard@uct.ac.za Sat Jan 5 09:14:16 2008
#
#
#          Enter a file name: mbox-short.txt
#          cwen@iupui.edu 5
#
#
#          Enter a file name: mbox.txt
#          zqian@umich.edu 195
#
#######################################################################################################

file_retrieve = input('Enter a file name: ') #user input for file name
file_show = open(file_retrieve) #open file

    

di = dict() #declaring dictionary
for line in file_show: #for loop for line in file_show
    if line.startswith('From '): #if statement variable line using method startswith to find 'From '
        line = line.rstrip() #takes out whitespace from the right of each element in line
        line = line.split() #assigning recieved to line splitting each element or word from the default space
        words = line[1] #assigns variable to parse element line[1]
    
        for word in words: #for loop word in words to execute when true
            di[words] = di.get(words,0) + 1 #dictionary uses get to add variable to key and iterate count + 1
               
         
most = -1 #assigning variable to -1 for dictionary item value
email = None #assigning variable email equal to None for dicitonary item key
temp = list() #temp variable for list to store key and value

for key,value in di.items(): #for loop - for dictionary items key and value execute when true 
    if value > most: #conditional if statement value is greater than most will execute
        email = key #variable email equal to dictionary key 
        most = value #variable most equal to dictionary value
        new_temp = (value,key) #assigning variable new_temp list equal to key and value
        temp.append(new_temp) #appending values from new_temp to list temp
    biggest = max(most)   
    temp = sorted(temp) #temp values sort in order
    break #end program   
print(biggest) #print values of email and most
    
    












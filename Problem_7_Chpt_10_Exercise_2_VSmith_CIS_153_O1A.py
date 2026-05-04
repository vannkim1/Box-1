######################################################################################################
#
# Vanna Smith
# Chapter 10- Assignment #7:
#
# Exercise 2: This program counts the distribution of the hour of the day for each
#             of the messages. You can pull the hour from the “From” line by finding the time
#             string and then splitting that string into parts using the colon character. Once
#             you have accumulated the counts for each hour, print out the counts, one per line,
#             sorted by hour as shown below.
#
#
#          python timeofday.py
#          Enter a file name: mbox-short.txt
#          04 3
#          06 1
#          07 1
#          09 2
#          10 3
#          11 6
#          14 1
#          15 2
#          16 4
#          17 2
#          18 1
#          19 1
#
#######################################################################################################


file_retrieve = input('Enter a file name: ') #user input for file name
file_show = open(file_retrieve) #opens file_show

    

di = dict() #declaring dictionary
for line in file_show: #for loop for line in file_show
    if line.startswith('From '): #if statement variable line using method startswith to find 'From '
        line = line.rstrip() #takes out whitespace from the right of each element in line
        line = line.split() #assigning recieved to line splitting each element or word from the default space
        words = line[5].split(':') #parse the element in line[5] and split the line at delimenator ':' to get the hour
          
        for word in words: #for loop word in words to execute while true
        
            di[word] = di.get(word,0) + 1 #dictionary uses get to add variable to key and iterate count + 1
         

temp = list() #assigning temp list
for key,value in di.items(): #for loop - for dictionary items key and value execute when true
    new_temp = (key,value) #variable new_temp list equal to dictionary key and value 
    temp.append(new_temp) #appending values from new_temp to list temp
    temp = sorted(temp, reverse=True) #temp values sort in order
    print(key,value) #print key and value
    
    if not line.startswith('From '): continue  #if conditional statement for line not starting with 'From ' to continue  
    break #end program 







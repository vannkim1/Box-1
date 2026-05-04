######################################################################################################
#
# Vanna Smith
# Chapter 6 - Assignment #5:
#
# Exercise #5 blackboard: Rewrite program number 4 so that the file has a number of names (1 per line). The program will print the
#                         usernames until all names read from file.
#
#
#
#
#######################################################################################################  
   
file_name = open('firstname.txt') #assigns the variable file_name to open file firstname.txt
file_show = file_name.read() #assigns file_show to read file_name
fname = file_show #sets fname equal to file_show for later use

for line in fname: #for statement for conditional variable line in fname - next line
    
    name = fname.split('\n') #setting fname to a list
    
    try: #try statement for exceptions
        count = 0 #sets the count to 0
        for count_name in name: #for statement for conditional count_name in variable name - next line
            count = count + 1 #increment the count by 1
        for i in range(count): #for statement, for method range set to count value - it will increment loop for variable i
            print(name[i]) # prints the name in the range value i
            continue #continue if loop true skipping next line
        break #ends program when loop is done
    except:#exception for errors
        ('Error')#prints error
        break#ends program after except is engaged


#End
  
   
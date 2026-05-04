######################################################################################################
#
# Vanna Smith
# Chapter 6 - Assignment #5:
#
# Exercise #6 blackboard: Rewrite program #5 so the usernames are also sent to an ouput file.
#
#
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
        for count_name in name:#for statement for conditional count_name in variable name - next line 
            count = count + 1 #increment the count by 1
        for i in range(count): #for statement, for method range set to count value - it will increment loop for variable i
        
            length = len(name[i]) #setting length to length value of variable name[] with variable i to use count in the range
        
            name_begin = name[i] #setting name_begin to value of variable name[] with variable i to use count in the range      
       
            name_end = name[i].endswith('\n') #setting name_end to value of variable name[] using method endswith '\n', for parsing end of string with variable i to use count in the range
        
            last_letter= name[i][length-1] #setting last_letter to length value - 1 of variable name[] with variable i to use count in the range
    
            middle_letter = name[i][length//2] #setting middle_letter to length value//2 of variable name[] with variable i to use count in the range
            file_output = open('firstname_output.txt', 'w') #opens the file firstname_output.txt
            
            file_output.write(name_begin[0], middle_letter, last_letter) #write method assigned to file_output
        
        print(name_begin[0], middle_letter, last_letter) #prints the first, middle, and last letter in the name
        print(name[i]) # prints the name in the range value i
        continue #continue if loop true skipping next line
        break #ends program when loop is done
    except: #exception for errors
        ('Error') #prints error
        break#ends program after except is engaged
file_output.close() #closes file_output





#End





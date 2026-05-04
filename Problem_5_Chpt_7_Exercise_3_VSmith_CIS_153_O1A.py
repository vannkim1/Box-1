######################################################################################################
#
# Vanna Smith
# Chapter 7 - Assignment #5:
# 
#
#  Exercise 3: Write s program with an harmless Easter Egg when th user types ' na na boo boo'.
#    Response: NA NA BOO BOO TO YOU - You have been punk'd!
#
#
#      Sample:
#              Enter the file name: mbox.txt
#              There were 1797 subject lines in mbox.txt
#              
#              Enter the file name: missing.tyxt
#              File cannot be opened: missing.tyxt
#             
#              Enter the file name: na na boo boo
#              NA NA BOO BOO TO YOU - You have been punk'd!
#              
#
#
#######################################################################################################


fname = input('Enter the file name: ') #assigning input for a file name to the variable fname


if fname == ('na na boo boo'): #if statement set parameters equal to 'na na boo boo'

    print('NA NA BOO BOO TO YOU - You have been punk''d!') #prints if conditionals are true in if statement
try: #try statement for exceptions
    file_retrieve = open(fname) #setting file_retrieve to open the file input in fname in try block
except: #try except block for any errors
    print('File cannot be opened:', fname) #prints when try and except block are true
    exit() #exits program when try and except block is executed


count = 0 #sets the count to 0
for line in file_retrieve: # for statement sets variable line in file_retrieve to conditional
    if line.startswith('X-DSPAM-Confidence:'): #if statement variable line using method startswith to find 'X-DSPAM-Confidence:'
        count = count + 1  #sets increment for count for 'X-DSPAM-Confidence:' occurances in each line
print('There were', count, 'spam confidence lines in', fname) #prints the count total




#End




   
    
    
    

    

    
    
    
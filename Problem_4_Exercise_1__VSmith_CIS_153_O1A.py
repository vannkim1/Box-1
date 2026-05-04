#####################################################################
#
# Vanna Smith
# Exercise # 4 - Assignment #1:
# Chapter 5
#
# Exercise 1:Write a program that takes user input for numbers. It will exit only when the user enters 'done'. The program
#            will print an error message for any other input. At the end it will print total count, total of integers and average of numbers.
#
#
# Example:
#
#     Enter a number: 4
#     Enter a number: 5
#     Enter a number: bad data
#     Invalid input
#     Enter a number: 7
#     Enter a number: done
#     16 3 5.333333333333333
#
#
#
######################################################################





count = 0 #set the variable count equal to 0 for a counter start point
total = 0.0 #set the variable total equal to 0.0 for a counter start point

while True: #while statement for a condtional loop to execute when parameters are true
    
        number = input('Enter a number: ') #assigns the variable number to user input 'Enter a number:  ' 
            
        if number == 'done': #if statement assigns the variable number with the conditional parameters equal to 'done' if true the next lines will execute
            break #exits program
            
        try: #try statement for input outside of the exception
            num_fl = float(number) #assigns the variable num_fl equal to the variable number with float type
            
        except: #except statement for input outside of the exception will execute if the try block is false
            print('Invalid input')
            continue #skips next iteration if except block is executed or true   
        
        count = count + 1 #assigns the variable count to count + 1 as a counter for the numbers entered. Adds one to original 0 count each time a new number is entered.
        total = total + num_fl #assigns the variable total to calculate the total + num_fl to add the totals of each number entered
        average = (total/count) #assigns the variable average to calcuate the variable total dived by count for the average of all the numbers entered
        
       
print('Total:', total, '\nCount:', count, '\nAverage:', average) #prints the 'total, count, average and the stored values in the variables
            
#End
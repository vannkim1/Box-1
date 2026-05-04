######################################################################################################
#
# Vanna Smith
# Exercise #4 - Assignment #4:
# Chapter 5
#
# Exercise #4 blackboard: Write a program that takes the sum of the positive even numbers. It should break and exit the loop
#                         on a negative number. If the number is a positive odd number, it should not take tally but continue to the
#                         rest of the loop.
#
#
#
#
#
#######################################################################################################



count_odd = 0.0 #setting the counter to 0.0 for variable count_odd
count_even = 0.0 #setting the counter to 0.0 for variable count_even

while True: #while function statement for a conditional parameter when it is true
    
    try: #try statement for the output that is outside of the exception
        
        num = float(input('Enter a number \n')) #assigning the variable 'num' to user input and the value to float type with an break line
    
        num_even_odd = float(num % 2) #assigning the variable num_even_odd to equal the remainder of the value in num divided by 2, for later use in even and odd identification
      
        if num_even_odd > 0: #if statement with the conditional parameters for the variable num_even_odd to execute when the value is greater than to 0. Identifies the odd number.
            
            print('negative number') #prints 'negative number' on the screen
            print(num,) #prints the value stored in the variable 'num' on the screen
            print('Goodbye') #prints 'Goodbye' on the screen
            break #exits the program
        
        if num_even_odd == 0: #if statement with the conditional parameters for the variable num_even_odd to execute when the value is equal to 0. Identifies the even number.
        
            count_even = count_even + num #assigning the variable 'count_even' to calculate the sum of count_even and num. To add the value of num in the variable count_even for a tally.
        
            print('even number:', num) #prints 'even number' and value in the variable 'num' on the screen
            print('total even:', count_even) #prints 'total even and the value in the variable count_even on the screen
            
        continue #continue statement skips next iteration and goes the beginning of loop if true
       
    except: #except statement executes if the conditional parameters in the try statement is false
        print('not a number') #prints 'not a number' on the screen
        break #exits the program
    
        
#End        
    
    



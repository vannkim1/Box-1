
#####################################################################
#
# Vanna Smith
# Assignment Problem #3
# Exercise #6: Rewrite the program for overtime pay with the function computepay. It should have the parameters hours and rate.
#
# Sample:
#          Enter your hours worked: 45
#          Enter your rate: 10
#          Your pay is: 475.0
#
######################################################################


def compute_pay(hours, rate): # defining function 'compute_pay' for calculating overtime pay when working more than 40hrs
    
    if hours == 40: # using if function for regular pay equal to 40hrs to variable 'hours', will execute lines in block if function parameters are true
      
        pay = hours * rate # calculating the payrate and assining it to variable 'pay' 
        return pay #returns the value in variable 'pay' created in previous line stored for later use
    
    else: # else function for if function, will execute following lines in block when if function parameters is not true
        
        hoursover = hours - 40 # assigns calculation for overtime pay to variable 'hoursover'
        regpay = 40 * rate # assigns calculations for regular pay rate to variable 'regpay'
        hoursover = (hoursover * rate) * 1.5 # assigning variable 'hoursover' to calculate the pay for hours worked over 40 with 1.5 pay rate 
        pay = hoursover + regpay # over time pay assigned and calculated to variable 'pay'
        return pay # returns the value in variable 'pay' created in previous line stored for later use

def main(): # defines the function 'main' for the main 

    prompt_hours = ('Enter your hours worked:\n') # creating the prompt for user input to store in the variable prompt_hours 
    hours = input(prompt_hours) # Assigning the value stored from input variable 'prompt_name' into new variable 'hours'
    prompt_rate = ('Enter your rate:\n') # creating the prompt for user input to store in the variable prompt_rate
    rate = input(prompt_rate) # Assigning the value stored from input variable 'prompt_name' into new variable 'rate'
    
    hours = float(hours) # assigning the variable hours to 'int' value type
    rate = float(rate) # assiging the variable rate to 'int' value type
    pay = compute_pay(hours, rate) #assings the variable 'pay' with the value stored in function 'compute_pay'
    print('Your pay is: ', pay) #prints 'Your pay is: and adds value stored in variable 'pay' from previous line
    
    
main() # calls function named 'main' and executes lines in the function


#End




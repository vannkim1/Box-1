#####################################################################
#
# Vanna Smith
# Assignment Problem #3
#Exercise Chapter 4 blackboard assignment #2: 
# 
# The following program has a number of errors.
#
#    Fix the code so it is correct.
#
#    Test with the following input:
#
#    total = 9, days = 30, result = 0.3
#    tatal = 0,  days = 31, results = 0
#    total = 3.1, days = 0, result = "Failure, something is wrong with the calculation"
#    total = 3.1, days = 30, result = .10333333
#
######################################################################

#defining the function 'get_total'
def get_total():
    count = input("Enter the total number of inches it has rained in the month:\n") #user input stored in variable 'count', and prompts the user from printed script "Enter the total number of inches it has rained in the month:" with a line break
    rain_total = float(count) #assigning the variable 'rain_total equal to value of 'count' and assigning value to type float
    return rain_total #return the value of variable 'rain_total'

#defining the function 'get_count'
def get_count():
    days = input("Enter the number of days for the month:\n") #user input stored in variable days, and prompts the user from printed script "Enter the number of days for the month:" with a line break
    num_days = int(days) #assigning the variable 'days' equal to value of 'num_days' and assigning value to type integer
    return num_days #return the value of variable 'days'

#defining the function 'calc_avg_daily_rain' and stores values inputs 'total' and 'days'
def calc_avg_daily_rain(total, days):
    daily_rain = total / days #assigning the variable 'rain_total' equal to value of 'count' and calculating the values in 'total' divided by 'days'
    return daily_rain #return the value of variable 'days'

#defining the function 'main'
def main():
    print("Let's calculate average rainfail:\n") #print "Let's calculate average rainfail:\n"
        
    try: #try statement for errors, if try is true the following lines will be performed if false the 'except' statement will execute
        total_rain = get_total() #assigning the variable 'total_rain' equal to the funciton value stored in 'get_total()' for later use
        day_count = get_count() #assigning the variable 'day_count' equal to the function value stored in 'get_count()' for later use
        result = calc_avg_daily_rain(total_rain, day_count) #assigning the variable 'result' with the function 'calc_avg_daily_rain' values in the stored input variables
        
        print("The avg daily rainfall for the month is: ", result) #print "The avg daily rainfall for the month is: " with the stored value of the variable 'result' with the calculated average daily rain total
        
    except: # except statement for the error condition if 'try' is false
        print("Failure, something is wrong with the calculation") #print the script "Failure, something is wrong with the calculation" on the screen
    
    
main() # calling on the function main for execution of code block

#End
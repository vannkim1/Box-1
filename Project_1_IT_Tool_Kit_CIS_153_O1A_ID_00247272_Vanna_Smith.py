
#####################################################################
#
# Vanna Smith
# Student ID: 00247272
# Project 1 - Assignment #1:
# CIS 153-O1A
# Description:
#    
#      Write a program that has an IT tool kit with the following:
#
#       -Help Desk Menu for user troubleshooting with user input.
#       -Calculator for IT equiptment cost with user input.
#       -Data Center for temprature checks with user input.
#       -Tester for network speed with user input.
#
#     (Program will ask user for their name and welcome them. It will present them with
#     a menu with a list for the tool options. User will be able to pick an option and run
#     the task in that tool. The program will say goodbye and stop after they are finished.
#     If an invalid selection the program will show an error message and stop.)
#
######################################################################


#******************************Calculater Equiptment Cost Function******************************

#defining the function calculator_equiptment_cost for calculating the IT equiptment cost and total cost reporting. For later call and execution.
def calculator_equiptment_cost():
    
    #**********body of function calculator_equiptment_cost lines below***********
    
    print('IT Equipment Cost Calculator:\n') #prints 'IT Equipment Cost Calculator:' and a line break
    
    #****************laptop input block*************
    
    #lines below will ask the user for input and set values as well as calculate the total cost for the laptop(s) and the quantities needed from the input and values
    laptop_qty = int(input('Enter the laptop quantity:')) #assigning the variable laptop_qty for user input 'Enter the laptop quantity:' and set value as an integer
    laptop_cost= float(1200.0) #assigning the variable laptop_cost as a float type and the value of '1200.0'
    laptop_total_cost = (laptop_cost * laptop_qty) #assigning the variable 'laptop_total_cost' to use the values stored in the variables to multiply the laptop_qty to the laptop_cost for a new total cost-(laptop_cost * laptop_qty)
    total_cost = laptop_total_cost #assigning the variable 'total_cost' to the stored value in 'laptop_total_cost' for later use
    
    #****************laptop output block*************
    
    #lines below will print information for user to view from the input and calculated values from the user, as output on the screen
    print('Laptop Quantity:', laptop_qty) #prints 'Laptop Quantity:' and the value stored in laptop_qty
    print('Cost:', laptop_cost) #prints 'Cost:' and the value stored in laptop_cost
    print('Total Cost: $', laptop_total_cost,'\n') #prints 'Total Cost: $' and the value stored in laptop_total_cost
    
    #****************router input block*************
    
    #lines below will ask the user for input and set values as well as calculate the total cost for the router(s) and the quantities needed from the input and values
    router_qty = int(input('Enter router quantity:')) #assigning the variable router_qty as a integer type with user input 'Enter router quantity:' 
    router_cost = float(150.0) #assigning the variable router_cost as a float type and the value '150.0'
    router_total_cost = router_cost * router_qty #assigning the variable 'laptop_total_cost' to use the values stored in the variables to multiply the router_qty to the router_cost for a new router_total_cost(router_cost * router_qty)
    total_cost = total_cost + router_total_cost #assigning the variable 'total_cost' to add the value stored from total_cost to the value in router_total_cost for later use
    
    #****************router output block*************
    
    #lines below will print information for user to view from the input and values from the user
    print('Router Quantity:', router_qty) #prints 'Router Quantity:' and the value of router_qty
    print('Cost:', router_cost) #prints 'Cost:' with the value in variable router_cost
    print('Total Cost: $', router_total_cost,'\n') #prints 'Total Cost: $' with the value of the variable router_total_cost 
    
    #****************external hard drive input block*************
    
    #lines below will ask the user for input and set values as well as calculate the total cost for the external hard drive(s) and the quantities needed from the input and values
    hard_drive_qty = int(input('Enter your external hard drive qty:')) #assigning the variable hard_drive_qty as an integer type with user input 'Enter your external hard drive qty:' 
    hard_drive_cost = float(80.0) #assigning the variable hard_drive_cost as a float type and the value '80.0'
    hard_drive_total_cost = hard_drive_cost * hard_drive_qty #assigning the variable 'hard_drive_total_cost' to use the values stored in the variables to multiply the hard_drive_qty to the hard_drive_cost for a new total cost-(hard_drive_cost * hard_drive_qty)
    total_cost = total_cost + hard_drive_total_cost #assigning the variable 'total_cost' to add the stored value in total_cost and hard_drive_total_cost for later use
    
    #****************external hard drive output block*************
    
    #lines below will print information for user to view from the input and values from the user
    print('External Hard Drive Quantity:', hard_drive_qty) #prints 'External Hard Drive Quantity:' and the stored value of hard_drive_qty
    print('Cost:', hard_drive_cost) #prints 'Cost:' and the stored hard_drive_cost
    print('Total Cost: $', hard_drive_total_cost,'\n') #prints 'Total Cost: $' with the value in the variable hard_drive_total_cost
    print('The total of price of equiptment is: $', total_cost) #prints 'The total of price of equiptment is: $' with the value in total_cost
    
#***************************Help Desk Query Function******************************
    
#defining the function 'help_desk_query_gen' for user input and output in yes or no responses to prompts, for troubleshooting known issues. For later call and execution.    
def help_desk_query_gen():

    #body of function help_desk_query_gen
    print('') #prints 'blank string' on the screen
    print('Help Desk Question Helper:\n') #prints 'Help Desk Question Helper:' and a line break
    
        #******input/output question 1 block*********
    
    query_num1 = input('1. Question: Is your computer turned on? (yes/no)\n') #assigning the variable query_num1 to get user input '1. Question: Is your computer turned on? (yes/no)' with page break for later use. 

    #if/elif statement will execute the following lines in the body to conditionals equal true:
    if query_num1 == 'yes': #if the variable query_num1 is equal to 'yes' the following lines in the body will execute
        #body of if statement:
        print('1. Response: Great! Lets check your network connection.\n') #prints '1. Response: Great! Lets check your network connection.' and a line break, if the variable query_num1 is equal to 'yes'
        #elif statement will execute the following lines in the body:
    if query_num1 == 'no': # elif function will execute the following lines in the body, if the variable query_num1 is equal to 'no'.
        #body of elif statement:
        print('1. Response: Please turn on the computer and reach out if you continue to have issues.\n') #prints '1. Response: Please turn on the computer and reach out if you continue to have issues.' and a line break
    
   #******input/output question 2 block*********
                  
    query_num2 = input('2. Question: Are you able to connect to the internet? yes/no\n') #assigning the variable query_num1 to get user input '2. Question: Are you able to connect to the internet? yes/no' with page break for later use.
        
    #if/elif statement will execute the following lines in the body to conditionals equal true:  
    if query_num2 == 'yes': #if statement will execute the following lines in the body, if the variable query_num2 is equal to 'yes'.
        #body of if statement:
        print('2. Let’s check the software?\n') #prints 'Let’s check the software?' and a line break
        #elif statement will execute the following lines in the body:
    if query_num2 == 'no': #elif statement will execute the following lines in the body, if the variable query_num2 is equal to 'no'.
        #body of elif statement:
        print('2. Response: Please restart your modem and router and reach out if you continue to have issues.\n') #prints '2. Response: Please restart your modem and router and reach out if you continue to have issues. and a line break
   
    #******input/output question 3 block*********  
           
    query_num3 = input('3. Question: Is a specific software application causing issues? (yes/no)\n') #assigning the variable query_num3 to get user input '3. Question: Is a specific software application causing issues? (yes/no)\n' with page break for later use.
        
    #if/elif statement will execute the following lines in the body to conditionals equal true:
    if query_num3 == 'yes': #if statement will execute the following lines in the body, if the variable query_num3 is equal to 'yes'.
        #body of if statement:
        print('3. Please restart application and reach out if you continue to have issues.\n') #prints 'Please restart application and reach out if you continue to have issues.' and a line break
        #elif statement will execute the following lines in the body:
    if query_num3 == 'no': #elif statement will execute the following lines in the body, if the variable query_num3 is equal to 'no'.
        #body of elif statement:
        print('3. Response: Sorry but we will have to escalate this issue to our software team.') #prints '3. Response: Sorry but we will have to escalate this issue to our software team.'
        print('We will call you back, goodbye.') #prints 'We will call you back, goodbye.'

 #*******************while True conditional statement************************   
    while True: #while statement: if conditional parameters are true then it will continue to execute until an exit conditional
        try: #try statement block for excepting outside of conditional parameters
            
            #if statement that has paramters and executes in those conditional parameters below: 
            if query_num1 == ('yes'):
                break #exits program
            if query_num1 == ('no'): 
                break #exits program
            if query_num2 == ('yes'):
                break #exits program
            if query_num2 == ('no'):
                break #exits program
            if query_num3 == ('yes'):
                break #exits program
            if query_num3 == ('no'):
                break #exits program
            
            else: #else statement for if/else will execute when if parameters are false
                print('error') #prints 'error
                break #exits program
            
        except: #except statement that executes if the try block conditional is not met
            print('error') #prints('')
            break #exits program
        #*****************doesn't work fully********************    
        
#**************************Check Temprature Function*****************************
        
#defining the function 'check_for_temperature_choice' for user input to get the temperature and output safety information. For later call and execution.     
def check_for_temperature_choice():
    
  #***********************try/except block statement************************
    try:
        #body of the function check_for_temperature_choice lines below:
        temp_choice = int(input('Choose degree measurement?\n 1.Celcius\n 2.Farenheit\n')) #assigning the variable temp_choice for user input 'Choose degree measurement?' line break, ' 1.Celcius' line break '2.Farenheit' for choice of degree   
        
    #****************Choice 1.Celcius*************
    
#if/elif statement will execute the following lines in the body to conditionals equal true:
        if temp_choice == 1: #if statement will execute the following lines in the body, if the variable temp_choice is equal to '1'. For the Celcius degree option.
            #Body of the if statement in the lines below:
            temp_num = float(input('What is the temperature in degrees Celcius?\n')) #assigning the variable temp_num to float type for user input 'What is the temperature?' and a line break
            if temp_num <= 14.9: #if statement will execute the following lines in the body, if the variable temp_num is less than or equal to 14.9.
                #body of elif statement:
                print('Alert, temperature too cold!') #prints 'Alert, temperature too cold!'    
            elif temp_num >= 31.9: #elif statement will execute the following lines in the body, if the variable temp_num is greater than or equal to 31.9.
                #body of elif statement:
                print('Alert, temperature too hot!') #prints 'Alert, temperature too hot!' 
            else: #else statement for if/else statement
                #body of elif statement:
                print('Temperature is within safe limits.') #prints 'Temperature is within safe limits.'
     
    #**************Choice #2 Farenheit**************
                
#if/elif statement will execute the following lines in the body to conditionals equal true:     
        if temp_choice == 2: #if statement will execute the following lines in the body, if the variable temp_choice is equal to '2'. For the Farenheit degree option.
                #body of the if statement in the lines below:
            temp_num = float(input('What is the temperature in degrees Farenheit?\n')) #assigning the variable temp_num to float type for user input 'What is the temperature?' and line break
            if temp_num <= 58.9: #if statement will execute the following lines in the body, if the variable temp_num is less than or equal to 58.9.
                #body of elif statement:
                print('Alert, temperature too cold!') #prints 'Alert, temperature too cold!'
            elif temp_num >= 89.5: #if statement will execute the following lines in the body, if the variable temp_num is greater than or equal to 89.5.
                    #body of elif statement:
                print('Alert, temperature too hot!') #prints 'Alert, temperature too hot!'
            else: #else statement for if/else statement
                #body of elif statement:
                print('Temperature is within safe limits.') #prints 'Temperature is within safe limits.'
    except:
        print('Invalid option')
   #***********************try/except block statement************************
        
#**********************Network Speed Function**************************
            
#defining the function 'test_network_speed' for user input to output appropriate network capicity. For later call and execution          
def test_network_speed():
    #Body of 'test_network_speed' function lines below:
    network_speed = input('What is the network speed?\n') #assigning variable network_speed with user input 'What is the network speed?' and a line break 
    
  #***********************try/except block statement************************  
    try: #try statement for testing any conditionals that are outside of the acceptable parameters
        speed = float(network_speed) #assigning variable speed with value in network_speed to float type for later use
        print('Network speed capacity:\n') #prints 'Network speed capacity:' and a line break
    
#if/elif statements will execute the following lines in the body to conditionals equal true:
        if speed >= 500: #if statement conditional: if value in variable speed is greater than or equal to 500 then statement will be executed in the following lines
            #body of elif statement:
            print('Extensive online gaming.') #prints 'Extensive online gaming.'
            print('Large network of devices.') #prints 'Large network of devices.'
   
        elif speed <= 500 and speed > 100: #elif statement conditional: if value in variable speed is less than or equal to 500 and greater than 100 then statement will be executed in the following lines
            #body of elif statement:
            print('High-end online gaming') #prints 'High-end online gaming'
            print('Large data transfers') #prints 'Large data transfers'
            print('High-demand applications') #prints 'High-demand applications'
   
        elif speed <=100 and speed >=50: #elif statement conditional: if value in variable speed is less than or equal to 100 and greater than or equal 50 then statement will be executed in the following lines
            #body of elif statement:
            print('Multiple HD/4K streams') #prints 'Multiple HD/4K streams'
            print('Heavy online gaming') #prints 'Heavy online gaming'
            print('Large file downloads') #prints 'Large file downloads'
    
        elif speed <=50 and speed >= 25: #elif statement conditional: if value in variable speed is less than or equal to 50 and greater than or eual to 25 then statement will be executed in the following lines
            #body of elif statement:
            print('4K video streaming') #prints '4K video streaming'
            print('High-quality online gaming') #prints 'High-quality online gaming'
   
        elif speed <= 25 and speed >= 10: #elif statement conditional: if value in variable speed is less than or equal to 25 and greater than or equal to 10 then statement will be executed in the following lines
            #body of elif statement:
            print('HD video streaming') #prints 'HD video streaming'
            print('Moderate online gaming') #prints 'Moderate online gaming'

        elif speed <= 10 and speed >= 5: #elif statement conditional: if value in variable speed is less than or equal to 10 and greater than or equal to 5 then statement will be executed in the following lines
            #body of elif statement:
            print('SD video streaming') #prints 'SD video streaming
  
        elif speed <= 5 and speed >= 0: #elif statement conditional: if value in variable speed is less than or equal to 5 and greater than 0 then statement will be executed in the following lines
            #body of elif statement:
            print('Basic browsing') #prints 'Basic browsing'
            print('Email') #prints 'Email'
            
    except: #except statement for conditionals outside of the parameters accepted, will execute if conditions are false
        print('Invalid') #prints 'Invalid'
        
   #***********************try/except block statement************************
    
#************************Greeting Function*************************

#defining the function 'print_greeting' for user input and greeting in the next lines for later call and execution        
def print_greeting(name):
    
    print('Welcome!', name) #prints the script 'Hello' and uses input for the user's name
    print('') #prints a blank line
    return name #returns the variable name from user input for later use

#********************Main Function****************************

#defining the function 'main' for the main structure, call, and execution of functions for the program
def main():
    
#****************Body of 'main' function lines below:**************************
    
    #************User name output/input****************
    
    prompt_name = input ('What is your name?\n') #assigns variable prompt_name for the user input to 'What is your name?' with a page break
    name = prompt_name # assigning variable name, set to equal the value in variable prompt_name for later use
    print_greeting(name) #calls and executes the function print_greeting(name) with the value stored in the variable 'name' from user input.
    
    #************IT menu output****************
    
    print('IT Tool Menu:\n') #prints 'IT Tool Menu:' and line break onto the screen
    print('1. Equipment Cost Calculator.') #prints '1. Equipment Cost Calculator.' onto the screen
    print('2. Help Desk Query Generator.') #prints '2. Help Desk Query Generator.' onto the screen
    print('3. Check Temperature Data.') #prints '3. Check Temperature Data.' onto the screen
    print('4. Network Speed Check.') #prints '4. Network Speed Check.' onto the screen
    print('5. End program.\n') #prints '5. End program.\n' onto the screen
        
    #**********************try/except block********************
    
    try: #try statement block will execute the sequences of statements. Will skip except block if conditionals in block are true.
        menu_choice = int(input('Choose a menu option above, 1-5.\n')) #assigns variable menu_choice to an integer type for the user input a menu choice 1-5, 'Choose a menu option above, 1-5.' with a page break
        #Body of try function lines below:
        if menu_choice == 1: #if statement with conditional of variable menu_choice equal to 1, will execute if true
            #body of if statement:
            calculator_equiptment_cost() #calls and executes the function 'calculator_equiptment_cost()'
        
        elif menu_choice == 2: #elif statement with conditional of variable menu_choice equal to 2, will execute if true
            #body of elif statement:
            help_desk_query_gen() #calls and executes the function 'help_desk_query_gen()'
            
        elif menu_choice == 3: #elif statement with conditional of variable menu_choice equal to 3, will execute if true
            #body of elif statement:
            check_for_temperature_choice() #calls and executes the function 'check_for_temperature_choice()'
                   
        elif menu_choice == 4: #elif statement with conditional of variable menu_choice equal to 4, will execute if true
            #body of elif statement:
            test_network_speed() #calls and executes the function 'test_network_speed()'
            
        elif menu_choice == 5: #elif statement with conditional of variable menu_choice equal to 5, will execute if true
            #body of elif statement:
            print('Thank You.') #prints 'Thank You.' onto the screen
                    
    except: # except statement block will execute if there is an exception to the conditionals from the try statement block. 
        #Body of except function lines below:
        print('Invalid option') #prints 'Invalid option'
   
   #******************try/except block************************ 

main() #calls function named 'main' and executes function outside of conditionals

print('Goodbye') #prints 'Goodbye' as the output onto the screen in main function outside of conditionals

#End




#####################################################################
#
# Vanna Smith
# Exercise #4 - Assignment #2:
# Chapter 5
# Description:
#
#  Exercise 2: Write a program that prompts for a list of numbers. It should print the numbers at the end with the
#              maximum and minimum numbers.
#
# 
######################################################################


while True: #while statement for a condtional loop to execute when parameters are true
    
    larger = None  #assigns the variable larger with the value None. A python function that allows no value for count so there is no issue in conditionals reading/comparing  0.
    
    for num_list in [45, 6, 7, 23, 100]: #for loop assigning the value of num_list to a list of numbers[] for conditional parameters
        
        if larger is None:  #if statement with the conditional of when larger is None than the condition is true and will execute
            larger = num_list #the variable larger is assigned equal to variable value of 'num_list'
        
        elif num_list > larger: #elif else/if statement with the conditional parameters is greater than larger, equal to true will execute 
            larger = num_list #assigned variable larger equal to the value in variable 'num_list'
        print('Loop: ', num_list, larger) #prints 'Loop: ' and the value of variable 'num_list and larger' on the screen
        print('Largest number: ', larger) #prints 'Largest number: ' and the value of variable 'larger' on the screen
        
    smaller = None #assigns the variable smaller with the value None. A python function that allows no value for count so there is no issue in conditionals reading/comparing  0.
    
    for num_list in [4, 6, 86, 9, 2]: #for loop assigning the value of num_list to a list of numbers[] for conditional parameters
        
        if smaller is None: #if statement with the conditional of when smaller is None than the condition is true and will execute
            smaller = num_list#the variable smaller is assigned equal to variable value of 'num_list'
        
        elif num_list < smaller: #elif  else/if statement with the conditional parameters is greater than larger, equal to true will execute
            smaller = num_list #assigned variable larger equal to the value in variable 'num_list'
        print('Loop: ', num_list, smaller) #prints 'Loop: ' and the value of variable 'num_list and smaller' on the screen
        print('Smallest number: ', smaller) #prints 'Smallest number: ' and the value of variable 'smaller' on the screen
    
    break #exits program
    
print('') #prints empty line ''
print('Min number:', smaller) #prints 'Min number:' and value in variable smaller on the screen
print('Max number:', larger) #prints 'Max number:' and value in variable larger on the screen

        

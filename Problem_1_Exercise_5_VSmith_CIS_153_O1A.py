
#####################################################################
#
# Vanna Smith
# Assignment Problem #1
# Exercise # 5
# Exercise 5:
# Write a program which prompts the user for a Celsius tem perature, convert the temperature to Fahrenheit, and print out the converted temperature
#
# 
######################################################################





prompt_celcius = 'What is the degree in celcius?\n' #creates and assigns a the script "What is the degree in celcius?" into the variable prompt_celcius for later use 
celcius = input(prompt_celcius) # creates and assigns the variable prompt_celcius as an input into the variable celcius for later use

print('The degree in farenheit is:\n') #prints the string "The degree in farenheit is:" 
farenheit = int(celcius) * (9 / 5) + 32 #creates a variable farenheit and stores the calculated value from the formula that converts the input from the variable celcius to farenheit
print(farenheit) #prints the value stored in the variable farenheit


#End












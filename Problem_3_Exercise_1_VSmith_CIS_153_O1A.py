
#####################################################################
#
# Vanna Smith
# Assignment Problem #3
# Exercise 1: Run the program below to see what you get.
#
#              random.randint(5, 10)
#
#              t = [1, 2, 3]
#              random.choice(t)
#
######################################################################

import random # 'import' statement for use of library for built-in function of python 'random'

rand_num1 = random.randint(5, 10) # setting variable rand_num1 to the function 'random.randint', random integer between 5-10 
print(rand_num1) #Prints the data stored in variable 'rand_num1' on the interpreter screen

num = [1, 2, 3] # assigns the variable 'num' with the value range '1,2,3'
rand_num2 = random.choice(num) # assigns the variable 'rand_num2' with the values equal to random choice function random.choice from variable 'num' in the previous line
print(rand_num2) #prints the stored value in variable 'rand_num2' on the interpreter screen

#End
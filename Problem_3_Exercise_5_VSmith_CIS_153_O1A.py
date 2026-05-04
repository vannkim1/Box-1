
#####################################################################
#
# Vanna Smith
# Assignment Problem #3
# Exercise 5: What will the following Python program print out?
# 
#    a) Zap ABC jane fred jane
#    b) Zap ABC Zap
#    c) ABC Zap jane
#    d) ABC Zap ABC
#    e) Zap Zap Zap
#
#    Answer: d) ABC Zap ABC
######################################################################

#defining the function for 'fred'
def fred():
    print("Zap") #prints 'Zap'

#defining the function for 'fred'
def jane():
    print("ABC") #prints 'ABC'
    
jane() # calls and executes the function jane
fred() # calls and executes the function fred
jane() # calls and executes the function jane


#End

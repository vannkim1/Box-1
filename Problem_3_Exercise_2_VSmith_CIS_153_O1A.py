
#####################################################################
#
# Vanna Smith
# Assignment Problem #3
#Exercise 2: Move the last line of this program to the top, so the function
#            call appears before the definitions. Run the program and see what error
#            message you get.
#
#       ***Error message when run***
#
#          repeat_lyrics()
#       NameError: name 'repeat_lyrics' is not defined
#
# 
######################################################################

repeat_lyrics() # moved from the bottom: calling for execution of function 'repeat_lyrics'

#defining the function for print_lyrics
def print_lyrics():
    print("I'm a lumberjack, and I'm okay.") # printing lyrics
    print('I sleep all night and I work all day.') # printing lyrics

#defining the function for repeat_lyrics
def repeat_lyrics():
    print_lyrics() # calling function print_lyrics
    print_lyrics() # calling function print_lyrics

# End












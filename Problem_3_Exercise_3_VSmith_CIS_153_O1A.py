
#####################################################################
#
# Vanna Smith
# Assignment Problem #3
# Exercise 3: Move the function call back to the bottom and move the
#             definition of print_lyrics after the definition of repeat_lyrics. What
#             happens when you run this program?
#
# Run - Result displayed:
#
#           I'm a lumberjack, and I'm okay.
#           I sleep all night and I work all day.
#           I'm a lumberjack, and I'm okay.
#           I sleep all night and I work all day.
#
######################################################################


#defining the function for repeat_lyrics
def repeat_lyrics():
    print_lyrics() # calling function print_lyrics
    print_lyrics() # calling function print_lyrics

#defining the function for print_lyrics
def print_lyrics():
    print("I'm a lumberjack, and I'm okay.") # printing lyrics
    print('I sleep all night and I work all day.') # printing lyrics

repeat_lyrics() # moved from the top to bottom: calling for execution of function 'repeat_lyrics'

# End

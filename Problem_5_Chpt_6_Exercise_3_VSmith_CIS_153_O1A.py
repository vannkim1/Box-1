######################################################################################################
#
# Vanna Smith
# Chapter 6 - Assignment #5:
#
# Exercise #3: Encapsulate this code in a function named count, and generalize it
#             so that it accepts the string and the letter as arguments.
#
#
#
#
#######################################################################################################




#defining function count()
def count():
    
    word = 'banana' # assigning variable word with string 'banana'
    count = 0 #assigning variable count to 0 for counter
    for letter in word: #for statement 
        if letter == 'a': #if statement with conditional letter equal to value 'a'
            count = count + 1 #adds 1 to counter
            print(count) #prints value in counter
            

            
#defining function main()    
def main():
    
    count() #calls function count()
    

    
    
main() #calls and exececutes funciton main()

#End



######################################################################################################
#
# Vanna Smith
# Chapter 14- Assignment #8:
#
# Exercise # 1 blackboard: Make a tkinter gui with a label and a button. When the user clicks the button, display hello in the label.
#
#
#
#######################################################################################################



from tkinter import * #built-in-library for tkinter


def okButtonFunction(): #Declaring ok button function 
    Outputlbl.config(text=str('Hello')) #assigning output for object label to 'Hello'


window = Tk() #creating object window from tkinter library reference Tk()
window.geometry("300x300") #sizing window object to 300x300

OKbtn = Button(window, text= "OK", font=("Helvetica", 22), #creating button OK button and parameters for button, text font and font size, text to 'OK', and when clicked follow Ok function block 
             command=okButtonFunction)

Outputlbl = Label(window, text= "", font=("Helvetica", 22)) #creating label and setting parameters for text '', font, and font size

OKbtn.place(x='100', y='50') #setting x,y postion for button
Outputlbl.place(x='100', y='130') #setting x,y position for label


window.mainloop() #end for tkinter to be able to finish output and display on screen


#end
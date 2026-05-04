######################################################################################################
#
# Vanna Smith
# Chapter 14- Assignment #8:
#
# Exercise #2 blackboard: Make a tkinter gui with a label, two textboxes, and a button.
#              Ask the user to enter a number in each text box. when the button is click, put the sum of the input into the label.
#
#            
#
#######################################################################################################



from tkinter import * #built-in-library for tkinter



def calc(): #defines function calc for calulator sum of two numbers
    num1 = float(operand1text.get()) #setting variable num1 to store value in float .get() in text box for first operand for later use
    num2 = float(operand2text.get()) #setting variable num1 to store value in float .get() in text box for second operand for later use
    
    add = num1 + num2 #setting variable add for calculating first value num1 to second value num2
    
    total = str(add) #setting total to string value in variable add
    outputLbl.config(text=total) #built in method config for label to display text value in variable total


window = Tk() #built in library Tk() to use window object for display

window.geometry("455x300") #window size set to 455x300
window.title("Add first number to second number") #window title set to Add first number to second number

operand1text = StringVar() #setting variable operand1text1 value in text box to string variable
operand2text = StringVar() #setting variable operand1text2 value in text box to string variable



calcBtn = Button(window, text="Calculate", font=("Helvetica", 14), command=calc) #creating calc. button and setting parameters for text '', font, and font size, click parameters to function block calc()
input1Ent = Entry(window,font=("Helvetica", 14), textvariable=operand1text) #creating textbox and setting parameters for text '', font, and font size setting value to operand1text for later use
input2Ent = Entry(window,font=("Helvetica", 14), textvariable=operand2text) #creating textbox and setting parameters for text '', font, and font size setting value to operand2text for later use
outputLbl = Label(window, text="0", font=("Helvetica", 14)) #creating output label and setting parameters for text '', font, and font size


calcBtn.place(x='180', y='100') #setting x,y position of calc. button
input1Ent.place(x='10', y='10') #setting x,y position of calc. button
input2Ent.place(x='220', y='10') #setting x,y position of calc. button
outputLbl.place(x='220', y='200') #setting x,y position of calc. button

window.mainloop() #end for tkinter to be able to finish output and display on screen


#end
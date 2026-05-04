######################################################################################################
#
# Vanna Smith
# Exercise #1 - Assignment #5:
# Chapter 7
#
# Exercise #4 blackboard: Exercise 1: Write a program to read through a file and print the contents of the
#                                     file (line by line) all in upper case. Executing the program will look as follows:
#
#                                   python shout.py
#                                   Enter a file name: mbox-short.txt
#                                   FROM STEPHEN.MARQUARD@UCT.AC.ZA SAT JAN 5 09:14:16 2008
#                                   RETURN-PATH: <POSTMASTER@COLLAB.SAKAIPROJECT.ORG>
#                                   RECEIVED: FROM MURDER (MAIL.UMICH.EDU [141.211.14.90])
#                                   BY FRANKENSTEIN.MAIL.UMICH.EDU (CYRUS V2.3.8) WITH LMTPA;
#                                   SAT, 05 JAN 2008 09:14:16 -0500
#                         
#
#
#
#
#
#######################################################################################################

file_retrieve = open("mbox-short.txt") #sets the variable file_retrieve to open a file 

file_show = file_retrieve.read() #sets the variable file_show to use the method read to read the file value in file_retrieve
new_file = file_show.upper() #sets the variable new_file equal to method 'upper' to change the characters of the file to all upper caps

print(new_file) #prints the uppercase version of the file from 'new_file'







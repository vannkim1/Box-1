######################################################################################################
#
# Vanna Smith
# Chapter 12- Assignment #9:
#
# Exercise 2: Change your socket program so that it counts the number of characters it has received and stops displaying any text after it has shown 3000
#             characters.
#             The program should retrieve the entire document and count the total number of
#             characters and display the count of the number of characters at the end of the
#             document.
#
#
#######################################################################################################

import socket #python built in library for socket

mysock = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #define/call socket packet assign to variable mysock
mysock.connect(('data.pr4e.org', 80)) #connecting socket to http/ host
cmd = 'GET http://data.pr4e.org/romeo-full.txt HTTP/1.0\r\n\r\n'.encode() #encode socket to send to url
mysock.send(cmd) #send socket packet

size = 0 #assigning size to zero for iteration counting
while True: #while loop executes when conditional is true
    info = mysock.recv(9500) #assigning info to recieve 3000 words at a time for data packet
    if len(info) < 1: break #if statement for conditional to execute while length of info is less than 1 to exit program
    size = size + len(info) #assigning size to size plus the length of info for iteration in loop
    if len(info) == 3000: break #if statement for conditionals length of info is equal to 3000 to break     
    print('\n',info, end = '') #prints socket packet
    
print('\n\n',size, 'characters copied.') #prints the value iteration in size and text 'characters copied'


mysock.close() #closes socket packet


#end









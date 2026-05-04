######################################################################################################
#
# Vanna Smith
# Chapter 12- Assignment #9:
#
# Exercise 1: Change the socket program socket1.py to prompt the user for the
#             URL so it can read any web page.
#             You can use split('/') to break the URL into its component parts so you can
#             extract the host name for the socket connect call. Add error checking using try
#             and except to handle the condition where the user enters an improperly formatted
#             or non-existent URL.
#
#
#######################################################################################################

import socket #python built in library for socket

# This is using HTTP 1.0 - not all servers support the oldest protocol
# Try http://data.pr4e.org/romeo.txt if your server fails.

while True: #while loop to execute when conditional is true
    try: #try and except block for exceptions or errors
        url_input = input('Enter url: ') #user input - enter url
        words = url_input.split('/') #split url into sections - for user input 
        host = words[2] #parse element for user input to pull up url  
    
        mysock = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #define/call socket packet assign to variable mysock
        mysock.connect((host, 80)) #connecting socket to http/ host
        mysock.send(('GET '+url_input+' HTTP/1.0\r\n\r\n').encode()) #encode socket to send to url

        while True: #while loop will execute when contionals are true
            socket_data = mysock.recv(512) #recieve socket in 512 charcters at a time into var data
            if (len(socket_data) < 1): #if statement will be true for the length of socket var data if less than 1
                break #if statement will break when parameters are true
            print(socket_data.decode(), end= '') #decodes socket packet and printed
        else: #else/if statement executes when if parameters are false
            mysock.close() #closes socket packet
            break #end loop
    except: #except block executes when try block is true for errors
        print('Error') #prints 'Error' from execution of exception block         



#end



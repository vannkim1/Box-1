######################################################################
#
# Vanna Smith
# Student ID: 00247272
# Project 3 - Assignment #3:
# CIS 153-O1A
# Description:  Write a program requires a user to create a new account with the following:
#
# Project 3 – Apache Access Log Analysis 
#  
#         Objectives:
#               •Utilize comments to for a comment header and to enhance code readability.
#               •Define and use variables for data storage and manipulation.
#               •Demonstrate an understanding of data types by casting when appropriate. .
#               •Implement conditional expressions and decision structures to guide program flow.
#               •Capture and respond to user input by printing to the console.
#               •Define and use functions, including those that are “fruitful” (return values) and accept parameters.
# 
#
#
#########################################################################################################################################################


import re #import built-in library re for using regular expressions


while True: #while loop will execute if conditionals are true
    try: #try and except function for exceptions - it will execute if true
        user_input = input('Enter a file:\n') #user input for file entry
        file_retrieve = open(user_input, 'r') #open file from user input 
        break #exits program
    except: #try and except function for exceptions - it will execute if true
        print('Invalid file!') #prints 'Invalid file!' from block when executed
        continue #will execute next executable lines
            

#**********************************************Log Parsing Function****************************************
# 1.Log Parsing Function:
#  •Extract key components (IP, datetime, requested resource, status, size) from log entries. 
#  •Use regular expressions to extract information from the log entry. 
#  •Open the log, for each entry, create a tuple of the key information. 
#  •Return a list of all tuples read from the file.
#************************************************************************************************************

#defining function log_parse()
def log_parse():
    
    file_txt1 = open('access_log_list.txt', 'w') #open file to write
    file_txt1.write('') #write ' ' to file - clear information from previous when opening file
    file_txt1.close() #close file    
        
        
        
    newlist_ip = [] #assigning list
    newlist_datetime = [] #assigning list
    newlist_resource = [] #assigning list
    newlist_status = [] #assigning list
    newlist_size = [] #assigning list
       
    
    ip_pattern = r'^[0-9]{2}\.[0-9]{3}\.[0-9]{2}\.[0-9]{2}' #pattern for findall match-regular expression
    datetime_pattern = r'[0-9]{2}\/[A-Z][a-z]+\/[0-9]+\:[0-9]+\:[0-9]+\:[0-9]+' #pattern for findall match-regular expression
    resource_pattern = r'\"([A-Z]+.+)\"' #pattern for findall match-regular expression
    status_pattern = r'1.1\"\s([0-9]{3})' #pattern for findall match-regular expression
    size_pattern = r'1.1\"\s[0-9]{3}\s([0-9]{4,5})' #pattern for findall match-regular expression 
    
                
    for line in file_retrieve: #for loop for line in file_read
        line = line.rstrip() #strip on the right of line value to parse word
        
        
        match_ip = re.findall(ip_pattern, line) #variable for match parse using re.findall 
        match_datetime = re.findall(datetime_pattern, line) #variable for match parse using re.findall 
        match_resource = re.findall(resource_pattern, line) #variable for match parse using re.findall 
        match_status = re.findall(status_pattern, line) #variable for match parse using re.findall  
        match_size = re.findall(size_pattern, line) #variable for match parse using re.findall 
        
        if len(match_ip) >0: #if statement for length of value match greater than 0 to execute while true
            for item_1 in match_ip: #for loop for item in list append iteration
                newlist_ip.append(item_1) #append variable new value to newlist
                ip_list = (item_1) #list set to item in list
                
        if len(match_datetime) >0: #if statement for length of value match greater than 0 to execute while true
            for item_2 in match_datetime: #for loop for item in list append iteration
                newlist_datetime.append(item_2) #append variable new value to newlist
                datetime_list = (item_2) #list set to item in list
        
        if len(match_resource) >0: #if statement for length of value match greater than 0 to execute while true
            for item_3 in match_resource: #for loop for item in list append iteration
                newlist_resource.append(item_3) #append variable new value to newlist
                resource_list = (item_3) #list set to item in list
                
        if len(match_status) >0: #if statement for length of value match greater than 0 to execute while true
            for item_4 in match_status: #for loop for item in list append iteration
                newlist_status.append(item_4) #append variable new value to newlist
                status_list = (item_4) #list set to item in list
                
        if len(match_size) >0: #if statement for length of value match greater than 0 to execute while true
            for item_5 in match_size: #for loop for item in list append iteration
                newlist_size.append(item_5) #append variable new value to newlist
                size_list = (item_5) #list set to item in list
                        
                
            textfile_log = open('access_log_list.txt', 'a') #open file to append to
            
            ip_tuple = (ip_list,) #list set to tuples
            datetime_tuple = (datetime_list,) #list set to tuples
            resource_tuple = (resource_list,) #list set to tuples
            status_tuple = (status_list,) #list set to tuples
            size_tuple = (size_list,) #list set to tuples
                
                
            for item in ip_tuple: #for loop to iterate items from tuple to file
                textfile_log.write('IP:') #writes to file
                textfile_log.write(item + '; ') #write method assigned to file_output
                   
            for item in datetime_tuple: #for loop to iterate items from tuple to file
                textfile_log.write('Date&Time:') #writes to file
                textfile_log.write(item + '; ') #write method assigned to file_output   
                    
            for item in resource_tuple: #for loop to iterate items from tuple to file
                textfile_log.write('Resource:') #writes to file
                textfile_log.write(item + '; ') #write method assigned to file_output
                    
            for item in status_tuple: #for loop to iterate items from tuple to file
                textfile_log.write('Status:') #writes to file
                textfile_log.write(item + '; ') #write method assigned to file_output
                
            for item in size_tuple: #for loop to iterate items from tuple to file
                textfile_log.write('Size:') #writes to file
                textfile_log.write(item + '\n ') #write method assigned to file_output
                     
                    
                    
                textfile_log.close() #closes file_output
                   
            print('IP:',ip_tuple,'Date and time:',datetime_tuple,'Resource:',resource_tuple,'Status:', status_tuple,'Size:', size_tuple) #prints tuple lists on screen
    
    return ip_tuple, datetime_tuple, resource_tuple, status_tuple, size_tuple  #return values of tuple lists in function
    
    

#*****************************************resource counting****************************************
# 2. Resource Counting Function:
# •Keep a tally of how often each resource is accessed and by which requester. 
# •This function takes a  parameter of the list of tuples of log entries – as described in the parsing function.
# •Create a dictionary to count resources and who requested them. Use resources as keys and as a value, create an empty list. The list will ultimately contain
#  tuples of requesters and the times they requested that resource. [(requester1, count), (requester2, count), …]
# •Traverse the list passed as a parameter. For each entry tuple in the list, get the resource. 
# oIf the resources is a key is in the dictionary
#   Check the tuples to see if the requester is in the list of tuples. If they are, increment the count
#   If they are not in the list, appends a new tuple to the list using the requester and a count of 1 – (requester, 1)
# oIf the resources is not a key in the dictionary
#   Enter it as a new key. The value should be a list with a single tuple – [(requester, 1)]
#*************************************resource counting**************************************************************

#declaring function resource_count()
def resource_count():
    
    resource = dict() #declaring dictionary
    for line in file_retrieve: #for loop for line in file_retrieve
        line = line.rstrip() #takes out whitespace from the right of each element in line 
        words = line.split(';') #assigning words to line splitting each element or word from the ;   
               
        for word in words: #for loop word in words to execute when true
            resource[word] = resource.get(word,0) + 1 #dictionary uses get to add variable to key and iterate count + 1 if the word is there and adding 1 for each occurance            
    
    largest = -1 #setting variable largest to -1 for conditional iteration
    name = None #setting variable the word to None for conditional iteration
    for key, value in resource.items(): #for loop for key and value in dictionary resource items
        print(key, value) #print key and value
        if value > largest: #if conditional set to value is greater than largest to execute when true
            largest = value #variable set to value of dictionary
            name = key #variable set to key of dictionary
    
    print(name, largest)   #print values of name and largest for the log counts
          


#*****************************************requester counting************************************************************
# 3. Requester counting function
# •Keep a tally of how often each requester made a request and a count of what they requested. This is like the Resource counting function, but the role of resource
#    and requester are swapped.  
# •This function takes a  parameter of the list of tuples of log entries – as described in the parsing function.
# •Create a dictionary to count requester and what they requested. Use requesters as keys and as a value, create an empty list. The list will ultimately contain
#    tuples of resources and the times they requested that resource. [(requester1, count), (requester2, count), …]
# •Traverse the list passed as a parameter. For each entry tuple in the list, get the resource. 
# oIf the requester is a key is in the dictionary
#     Check the tuples to see if the resource is in the list of tuples. If they are, increment the count.
#     If they are not in the list, appends a new tuple to the list using the resource and a count of 1 – (resource, 1)
# oIf the requester is not a key in the dictionary
#    Enter it as a new key. The value should be a list with a single tuple – [(resource, 1)]
# •This function returns the dictionary it creates.
# ***********************************************requester counting************************************************************

#defining function requester_counting()
def requester_counting():
    
    requester = dict() #declaring dictionary
    for line in file_retrieve: #for loop for line in file_retrieve
        line = line.rstrip() #takes out whitespace from the right of each element in line 
        words = line.split(';') #assigning words to line splitting each element or word from the ;   
               
        for word in words: #for loop word in words to execute when true
            requester[word] = requester.get(word,0) + 1 #dictionary uses get to add variable to key and iterate count + 1 if the word is there and adding 1 for each occurance            
    
    largest = -1 #setting variable largest to -1 for conditional iteration
    name = None #setting variable the word to None for conditional iteration
    for key, value in requester.items(): #for loop for key and value in dictionary resource items
        print(key, value) #print key and value
        if value > largest: #if conditional set to value is greater than largest to execute when true
            largest = value #variable set to value of dictionary
            name = key #variable set to key of dictionary
    
    print(name, largest)   #print values of name and largest for the log counts
                     

#*********************************************Report***************************************************************        
# 4. Analysis Functions:
# 1.Most Accessed Resource function: Analyze the resource counts dictionary to find the resource with the highest count. This requires sorting or applying a max
#   function to the dictionary values.
# 2.Top Requester function: Examine the requester info dictionary to identify the IP/domain with the highest request count. This involves aggregating total requests
#    per requester and identifying the maximum.
# 3.Most Requested Resource by Top Requester function: Within the requester info dictionary, for the top requester, identify which resource they accessed the most.
#   This may require additional sorting or aggregation within the nested structure for the top requester.
# 4.A report function: Report the following:
#  A summary of the most accessed resource, including its name and the number of times it was accessed.
#  The top requester's IP/domain, their total number of requests, and their most accessed resource.
#*******************************************Analysis******************************************************************

#declaring function report()
def report():
    
#     report = dict() #declaring requester dictionary
#     for line in file_retrieve: #for loop for line in file_retrieve
#         line = line.rstrip() #takes out whitespace from the right of each element in line
#         line = line.split()
#         words = line[0].split(';') #assigning variable words to line splitting each element or word from the ;    
#                
#         for word in words: #for loop, word is in words, to execute when true
#             report[word] = report.get(word,0) + 1 #dictionary uses get to add variable to key and iterate count + 1 if the word is there and adding 1 for each occurance
#             
#     
#     largest = -1 #setting variable largest to -1 for conditional iteration
#     name = None #setting variable the word to None for conditional iteration
#     for key, value in report.items(): #for loop for key and value in dictionary requester items
#         print(key, value) #print key and value
#         if value > largest: #if conditional set to value is greater than largest to execute when true
#             largest = value #variable set to value of dictionary
#             name = key #variable set to key of dictionary
#           
#     
#     print(max(name),max(largest)) #print max values of name and largest for the log counts  
    
    count = 0 #count set to 0 for iteration
    newlist_ip = [] #assigning list
    newlist_resource = []
    
    pattern_ip = r'[I].+' #pattern for matching the search for findall
    pattern_resource = r'([R].+)' #pattern for matching the search for findall
    
    for line in file_retrieve: #for loop for line in file_read
        line = line.rstrip() #strip on the right of line value to parse word
        match_ip = re.findall(pattern_ip, line) #variable for match parse using re.findall pattern
        count = count + 1 #count iteration adding 1 to count
        if len(match_ip) >0: #if statement for length of value match greater than 0 to execute while true
            new_ip = (match_ip[0]) #assigning variable new with value match[]
            newlist_ip.append(new_ip) #append variable new value to newlist
    
        match_resource = re.findall(pattern_resource, line) #variable for match parse using re.findall pattern
        count = count + 1 #count iteration adding 1 to count      
        if len(match_resource) >0: #if statement for length of value match greater than 0 to execute while true
            new_resource = (match_resource[0]) #assigning variable new with value match[]
            newlist_resource.append(new_resource) #append variable new value to newlist
    
   
    print('Resource and count:\n',count, new_resource,'\nUser Requester info:\n', new_ip) #print count and user input to display
    
    print(max(new_ip))
       
    
    
#************************Part 2***********************************************
# Program Requirements:
# 1. Program Structure:
# •Prompt the user to input the path to the access log file.
# •Display a menu of analysis options the user can perform on the log file.
# •Based on the user's selection, execute the corresponding analysis, and display the results.
# •Offer an option to exit the program.
#********************************************Main Function_Menu****************************************


#menu choices for user to choose log info options - defining function menu()
def menu():
    while True: #while loop to execute when conditional is true   
        print('Menu:') #prints 'Menu:' on the screen
        print('1. Log') #prints '1. Log' on the screen
        print('2. Resource Count') #prints '2. Resource Count' on the screen
        print('3. Requester Count') #prints '3. Requester Count' on the screen
        print('4. Report Analysis') #prints '4. Report Analysis' on the screen
        print('5. Exit') #prints '5. Exit' on the screen
        try: #try statement block will execute the sequences of statements if false
            menu_choice = int(input('Choose a menu option above, 1-5.\n')) #assigns variable menu_choice to an integer type for the user input a menu choice 1-5
             #Body of try function lines below:
            if menu_choice == 1: #if statement with conditional of variable menu_choice equal to 1, will execute if true
                 #body of if statement:
                log_parse() #executes when if statement is true  
            if menu_choice == 2: #elif statement with conditional of variable menu_choice equal to 2, will execute if true
                 #body of if statement:
                resource_count() #executes when if statement is true 
            if menu_choice == 3: #elif statement with conditional of variable menu_choice equal to 3, will execute if true
                 #body of if statement:
                requester_counting() #executes when if statement is true 
            if menu_choice == 4: #elif statement with conditional of variable menu_choice equal to 4, will execute if true
                 #body of if statement:
                report() #executes when if statement is true 
            if menu_choice == 5: #elif statement with conditional of variable menu_choice equal to 5, will execute if true
                 #body of elif statement:
                break # exits program
        
        except: #try and except for errors - will execute if conditionals are false
            print('option not valid try again') #prints 'option not valid try again'
            main() #executes in when try and except are executed

#*****************************Main function*************************

#defining the main function
def main():
   
    menu() #executes menu
#*************************************************End*********




main() #call and execute function menu()


#********************************************End*******************

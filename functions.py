"""
This file creates functions that allow the user to call methods created to attempt 
a typing test, see previously saved results, and alter a persistent list that contains
strings to be used for the typing test.

Functions:
    -calculate_wpm(total_words, time_elapsed)  
    -calculate_accuracy(user_attempt, test_string)
    -prepare_to_type()
    -typing_test(typing_test_phrases)
    -user_choice(user_data_file_name, user_name, phrase_list_file_name)
    -py_type_title()

"""

# Importing of modules
import os 
import time 
import random
import csv
from database_management import *
from phrase_management import *


def calculate_wpm(total_words, time_elapsed):
    """

    The calculate_wpm() accuracy divides the value of total_words by the value
    of time_elapsed to calculate the words per minute of a typing test conducted
    by the user.
    
    args:
    
        -total_words: The length of the user's typing test attempt, in terms of
        'words' (which for the case of calculating words per minute is calculated
        as the total length of the string / 5), which will be used as the dividend
        for the math needed to calculate the user's words per minute.
        
        -time_elapsed: The amount of time that the user took to complete their 
        typing test, which will be used as the divisor for the math needed to calculate 
        the user's words per minute.
    
    returns:
    
        -wpm: The value of total_words/time_elapsed returned as an integer.

    """
    
    wpm = total_words/time_elapsed # Calculates the user's words per minute by dividing the total words in the test string, by the time elapsed for the attempt.
    
    print("\nYou typed at", int(wpm), "wpm.\n")
    
    time.sleep(1)
    
    return int(wpm)


def calculate_accuracy(user_attempt, test_string):
    
    """

    The calculate_accuracy() function increments through the values of user_attempt
    and test_string simultaneously, looking for discrepancies between the two such 
    as different characters, missing characters, extra characters, missing words,
    extra words, missing spaces, or extra spaces. All of these factors are accounted
    for to calculate and return the percent of user_attempt that is the same as test_string.
        
    args:
    
        -user_attempt: A string that is acquired from the user input of the typing test in the
        typing_test() function. This string will be compared to the test_string to
        calculate accuracy.
        
        -test_string: A string that will be randomly selected from a separate list 
        of strings by the typing_test() function when the program is running. This 
        will be the base string that the user_attempt string will be compared to
        to calculate accuracy.
    
    returns:
    
        -percent_correct: The percentage of characters in the user_attempt string 
        that were the same as their corresponding characters in the test_list string.
        

    """
# Creation of variables
    test_list = test_string.split()  # Splits the test_string into a list for later traversal
    
    user_list = user_attempt.split()  # Splits the user_attempt string into a list for later traversal
    
    spaceless_attempt = user_attempt.replace(" ", "")  # Removes whitespace from user_attempt to possibly be used for final calculation of accuracy
    
    spaceless_test = test_string.replace(" ", "")  # Removes whitespace from test_string to possibly be used for final calculation of accuracy
    
    correct_count = 0 # Creates a variable to represent the number of characters shared between test_string and user_attempt
    
    percent_correct = 0  # Creation of this function's return variable
    
# Traversal of test_word and user_word to find shared characters
    for test_word, user_word in zip(test_list, user_list): # Traverses through test_list and user_list as parallel lists word by word
        
        for test_char, user_char in zip(test_word, user_word): # Traverses through each word in test_list and user_list as parallel lists character by character
            
            if test_char == user_char:  # Increments correct_count by 1 for every character shared at the same index for test_list and user_list
                correct_count += 1 
    
# Compares the lengths of user_list and test_list to choose between dividing correct_count by spaceless_attempt or spaceless_test to ensure accuracy in the calculation of percent_correct
    if len(user_attempt) > len(test_string):
        percent_correct = round(((correct_count / len(spaceless_attempt))*100), 2)
    
    else:
        percent_correct = round(((correct_count / len(spaceless_test))*100), 2)
    
    if percent_correct < 0.00: # Prevents percent_correct from being a negative number
        percent_correct = 0.00
    
    
    print(f"You typed with an accuracy of {percent_correct}%") # Prints percent_correct
    
    time.sleep(2)
    
# Looks for differences in the number of words between user_list and test_list, invalidating the user's attempt if one is found.
    if len(test_list) < len(user_list) or len(test_list) > len(user_list):
        print("The amount of words in your attempt differed from that of the provided phrase. This attempt is invalid.")
        
        time.sleep(2)
        
        percent_correct = "Invalid attempt"

    return(percent_correct)


def prepare_to_type():
    """

    The prepare_to_type() function implements print statements and the time.sleep()
    function to display a countdown for the user. This function is implemented as 
    part of the typing_test() function.
    
    args:
    
        No parameters 
    
    returns:
    
        No return

    """
    print("\nPrepare to type in...")
    
    time.sleep(1)
    
    print("3")
    
    time.sleep(1)
    
    print("2")
    
    time.sleep(1)
    
    print("1")
    
    print("GO!\n\n")
    
    time.sleep(1)



def typing_test(typing_test_phrases):
    """

    The typing_test() function chooses a random string from a predefined list of 
    strings (typing_test_phrases), displays it, and prompts the user to attempt to replicate
    the string as fast as possible. After the user makes their attempt, the user's
    words per minute and accuracy are calculated and printed. This function makes
    use of the prepare_to_type(), calculate_wpm(), and calculate_accuracy() functions
    in its operation.
    
    args:
    
        -typing_test_phrases: A list of strings that is used to randomly select 
        a string for the user to attempt to replicate.
    
    returns:
    
        -wpm: The user's words per minute based on their attempted recreation of
        the randomly selected string, calculated by the calculate_wpm() function.
        
        -user_accuracy: The user's accuracy based on their attempt recreation of
        the randomly selected string, calculated by the calculate_accuracy() funcion.

    """
    random_phrase = typing_test_phrases[random.randint(0, len(typing_test_phrases) - 1)]  # Randomly selects a string from typing_test_phrases
    
    prepare_to_type()  # Calls prepare_to_type to initiate a countdown
    
    print("Your Phrase: " + random_phrase + "\n")  # Prints the randomly selected string
    
    test_timer_start = time.time()  # Starts the timer used to calculate the time elapsed for the test
    
    user_attempt = input("Type here: ")  # Prompts the user to type the randomly selected string
    
    test_timer_end = time.time()  # Ends the timer used to calculate the time elapsed fo the test
    
    test_time_elapsed = (test_timer_end - test_timer_start)/60  # Uses test_timer_start and test_timer_end to calculate the time elapsed in minutes
    
    attempt_length = len(user_attempt)/5  # Divides the length of the user's attempt by 5 to find the amount of words in the attempt to calculate words per minute.
    
    wpm = calculate_wpm(attempt_length, test_time_elapsed) # Calls the calculate_wpm() function to calculate the user's words per minute
    
    user_accuracy = calculate_accuracy(user_attempt, random_phrase) # Calls the calculate_accuracy() function to calculate the user's accuracy
    
# Checks to see if the user's attempt exceeded 90% accuracy and 100 wpm, displaying a special message if conditions are met
    if user_accuracy != "Invalid attempt":
    
        if user_accuracy >= 90.00 and wpm >= 100:
            print("Impressive!")
            
            time.sleep(2)

    return(wpm, user_accuracy)


def user_choice(user_data_file_name, user_name, phrase_list_file_name):
    """

    Displays a menu with options for the user to select, letting them conduct a
    typing test, see their most recent results, manage the list of phrases for the 
    test, delete an account, or end the program.
    
    args:
    
        -user_data_file_name: The name of the file that holds user account data,
        used for reading and rewriting information regarding acccounts.
        
        -user_name: A variable that is changed as the user logs into and deletes
        accounts, that is used to ensure that data is saved properly by account within the
        separate csv file designated by user_data_file_name.
        
        -phrase_list_file_name: The name of the file that holds the phrases available
        for the typings test, used for reading and rewriting information regarding
        the possible typing test phrases.
    
    returns:
    
        No return

    """
    user_continuation_choice = True  # Creates a variable to serve as a condition for a while loop
    
    while(user_continuation_choice == True):  # Displays the menu, allowing the user to act within the program, until user_continuation_choice is set to False
        user_decision = input("\nWhat would you like to do?\n--------------------\n1: Attempt a typing test\n2: Print out most recent results\n3: Add a new phrase for the typing test\n4: Remove a phrase from the typing test\n5: Change an existing typing test phrase\n6: Delete an account\n7: End the program\n--------------------\nSelect one of the options 1-7: ")
        
        try: # Runs the following checks if no errors are founds
            
        # If the user inputted 1, a typing test will be conducted
            if int(user_decision) == 1: 
                
                typing_test_phrases = read_file_to_list(phrase_list_file_name)  # Extracts each line from the typing_test_phrases text file, and puts each one in a list
                
                user_wpm, user_accuracy = typing_test(typing_test_phrases)  # Conducts a typing test using the typing_test() function.
                
            # Updates the user's accuracy in the typing_test_user_info csv file if the most recent attempt didn't have an accuracy of "Invalid attempt"
                if user_accuracy != "Invalid attempt":
                    user_accuracy = round(user_accuracy, 2)
                    
                    update_single_dict_val(user_data_file_name, user_name, 'WPM', user_wpm)
                    
                    update_single_dict_val(user_data_file_name, user_name, 'ACCURACY', user_accuracy)
        
        # If the user inputted 2, their most recent valid typing test results will be printed    
            elif int(user_decision) == 2:
                
                user_wpm = read_single_dict_val(user_data_file_name, user_name, 'WPM')
                
                user_accuracy = read_single_dict_val(user_data_file_name, user_name, 'ACCURACY')
                
                if user_accuracy == 'None':  # If the user is using a new account that has not attempted a typing test, a string is printed to indicate that.
                    print("\nYou have not attempted a typing test yet.\n")
                    
                    time.sleep(1)
                    
                else:  # Prints a string displaying the user's most recent accuracy and words per minute
                    print(f"\nYour most recent attempt had an accuracy of {user_accuracy}%, and a speed of {user_wpm} words per minute.\n")
                    
                    time.sleep(3)
            
        # If the user inputted 3, the add_phrase() function is called, allowing the user to add a new phrase to the list of phrases for the typing test
            elif int(user_decision) == 3:
                add_phrase(phrase_list_file_name)
            
        # If the user inputted 4, the remove_phrase() function is called, allowing the user to remove a phrase from the list of typing test phrases
            elif int(user_decision) == 4:
                remove_phrase(phrase_list_file_name)
            
        # If the user inputted 5, the replace_phrase() function is called, allowing the user to change a phrase from the list of typing test phrases
            elif int(user_decision) == 5:
                replace_phrase(phrase_list_file_name)
            
        # If the user inputted 6, the user can delete an account from the typing_test_user_info csv file using the account_deletion() function
            elif int(user_decision) == 6:
                user_name = account_deletion(user_data_file_name)
            
        # If the user inputted 7, the program ends, and a parting message is displayed.
            elif int(user_decision) == 7:
                user_continuation_choice = False
                
                time.sleep(0.25)
                
                print("\nThank you for using PyType. I hope you enjoyed it. \n-By Abishai Merchant")
            else:
                print("That is not a valid option.")
        
        except: # Accounts for errors found when running the program, primarily if user_decision is something other than an integer
            
           print("That is not a valid option.\n")


def py_type_title():
    """

    The py_type_title() function prints out "PYTYPE" line by line as a large ascii 
    art title.
    
    args:
    
        No parameters
    
    returns:
    
        No return

    """
# Prints each line of the "PYTYPE" ascii art with a quarter of a second pause in between each line being printed
    print(" .----------------. .----------------. .----------------. .----------------. .----------------. .----------------. ")
    
    time.sleep(0.25)
    
    print("| .--------------. | .--------------. | .--------------. | .--------------. | .--------------. | .--------------. |")
    
    time.sleep(0.25)
    
    print("| |   ______     | | |  ____  ____  | | |  _________   | | |  ____  ____  | | |   ______     | | |  _________   | |")
    
    time.sleep(0.25)
    
    print("| |  |_   __ \   | | | |_  _||_  _| | | | |  _   _  |  | | | |_  _||_  _| | | |  |_   __ \   | | | |_   ___  |  | |")
    
    time.sleep(0.25)
    
    print("| |    | |__) |  | | |   \ \  / /   | | | |_/ | | \_|  | | |   \ \  / /   | | |    | |__) |  | | |   | |_  \_|  | |")
    
    time.sleep(0.25)
    
    print("| |    |  ___/   | | |    \ \/ /    | | |     | |      | | |    \ \/ /    | | |    |  ___/   | | |   |  _|  _   | |")
    
    time.sleep(0.25)
    
    print("| |   _| |_      | | |    _|  |_    | | |    _| |_     | | |    _|  |_    | | |   _| |_      | | |  _| |___/ |  | |")
    
    time.sleep(0.25)
    
    print("| |  |_____|     | | |   |______|   | | |   |_____|    | | |   |______|   | | |  |_____|     | | | |_________|  | |")
    
    time.sleep(0.25)
    
    print("| |              | | |              | | |              | | |              | | |              | | |              | |")
    
    time.sleep(0.25)
    
    print("| '--------------' | '--------------' | '--------------' | '--------------' | '--------------' | '--------------' |")
    
    time.sleep(0.25)
    
    print(" '----------------' '----------------' '----------------' '----------------' '----------------' '----------------' ")
    
    time.sleep(1)

"""
This file creates functions that interact with the typing_test_phrases.txt file.

Functions:

    -read_file_to_list(file_name)
    
    -write_list_to_file(file_name, list_name)
    
    -add_phrase(file_name)
    
    -remove_phrase(file_name)
    
    -replace_phrase(file_name)
"""
import os 
import time 
import random



phrase_file_name = "typing_test_phrases.txt"  # Assigns the name of the typing_test_user_info csv file to a variable for quick use in function arguments

def read_file_to_list(file_name):
    """

    Stores each line in the typing_test_phrases text file as individual elements
    in a list.

    
    args:
    
        -file_name: The name of the file that is going to be traversed and converted into a list of Strings
    
    returns:
    
        -phrase_list: The list comprised of each line of the typing_test_phrases
        text file.

    """
    with open(file_name, "r") as file:  # Opens the text file in read mode
            lines = file.read()  # Reads all of the lines in file as one String
            
            phrase_list = lines.split("\n")  # Splits the string into a list based on the location of each new line ("\n")
    
    return(phrase_list)

def write_list_to_file(file_name, list_name):
    """

    Rewrites the typing_test_phrases text file with values from a list of Strings

    
    args:
    
        -file_name: The name of the file that is going to be traversed and updated from a list of Strings
        
        -list_name: The name of the list that will be used to rewrite the file_name text file
    
    returns:
    
        No return

    """
    with open(file_name, "w") as file:  # Opens the file_name text file in write mode
        for phrase in list_name:  # Writes each element in list_name in the file_name text file along with a new line for every element except for the last one
            
            if phrase != list_name[-1]:  
                file.write(phrase + "\n")
            
            else:
                file.write(phrase)
    
    
def add_phrase(file_name):
    
    """

    Adds a new phrase to the list of typing test phrases

    
    args:
    
        -file_name: The name of the file that is going to be traversed, 
        converted into a list of Strings, and updated at the end of the function
    
    returns:
    
        No return

    """

    phrase_num = 0  # Creates a variable that will increment to display the phrases in a numbered list

    phrase_list = read_file_to_list(file_name)

    # Prints the phrases from the list individually, each with corresponding numbers starting from 1.
    print("\nCurrent typing test phrases\n----------------------------------------")
    
    for phrase in phrase_list:
        phrase_num += 1 
        
        print(f"{phrase_num}: {phrase}")
        
    print("----------------------------------------")
    
    # Allows the user to type in new phrases that they would like to add to the list until one fits the specified criteria and ends the loop
    while True:
    
        new_phrase = input("What new phrase would you like to add? (Must be at least 5 words): ")
        
        new_phrase_by_word = new_phrase.split()  # Splits the phrase that the user inputted into a list
        
        time.sleep(0.25)

        if new_phrase in phrase_list:  # Checks to see if the phrase that the user inputted would repeat an existing phrase, and preventing it from being added if so
            print("\nThat phrase is already in the list.\n")
            
            time.sleep(1)
        
        elif len(new_phrase_by_word) < 5:  # Checks the length of the user's input by finding the length of the string created from the input. If the phrase is less than 5 words, it will not be added to the list
            print("\nThat phrase is too short.\n")
            
            time.sleep(1)
        
        else:
            phrase_list.append(new_phrase)  # If all conditions are met (not a repeat, and 5 or more words), the phrase is added to the list of Strings
            
            print("\nYour new phrase has been added.")
            
            time.sleep(1)
            
            break
    
    write_list_to_file(file_name, phrase_list)  # The typing_test_phrases text file is updated with the new phrase





def remove_phrase(file_name):
    """

    Removes a phrase from the list of typing test phrases

    
    args:
    
        -file_name: The name of the file that is going to be traversed, 
        converted into a list of Strings, and updated at the end of the function
    
    returns:
    
        No return

    """
    phrase_num = 0  # Creates a variable that will increment to display the phrases in a numbered list

    phrase_list = read_file_to_list(file_name)
    
    # Prints the phrases from the list individually, each with corresponding numbers starting from 1.
    print("\nCurrent typing test phrases\n----------------------------------------")
    
    for phrase in phrase_list:
        phrase_num += 1 
        
        print(f"{phrase_num}: {phrase}")
        
    print("----------------------------------------")
    
    # Allows the user to input numbers corresponding to phrases to try to remove them from the list, breaking the loop when they finally do remove an element.
    while True:
    
        try:  # Executes the following code as long as no errors occur
            phrase_index = input("What phrase would you like to remove? (Type the number next to it): ")
            
            phrase_index = int(phrase_index)
            
            phrase_list.pop(phrase_index - 1)
            
            time.sleep(0.25)
            
            print("\nThat phrase has been removed.")
            
            time.sleep(1)
            
            break
        
        except:  # Handles errors in the running of the try statement, such as a variable not being able to be converted to an integer, by displaying a message, showing that the user's choice was invalid.
            print("\nThat is not a valid option.\n")
            
            time.sleep(1)
    
    write_list_to_file(file_name, phrase_list)  # Updates the typing_test_phrases text file with the chosen phrase removed


def replace_phrase(file_name):
    """

    Replaces a phrase from the list of typing test phrases with a new one typed 
    by the user

    
    args:
    
        -file_name: The name of the file that is going to be traversed, 
        converted into a list of Strings, and updated at the end of the function
    
    returns:
    
        No return

    """
    phrase_num = 0  # Creates a variable that will increment to display the phrases in a numbered list

    phrase_list = read_file_to_list(file_name)

    # Prints the phrases from the list individually, each with corresponding numbers starting from 1.
    print("\nCurrent typing test phrases\n----------------------------------------")
    
    for phrase in phrase_list:
        phrase_num += 1 
        
        print(f"{phrase_num}: {phrase}")
        
    print("----------------------------------------")
    
    # Allows the user to attempt to replace a phrase until they can successfully input a number that is within the proper range, and input a new phrase of at least 5 words, which then breaks the loop
    while True:
        
        try:  # Executes the following code, until an error occurs.
        
            # Creates variables to find what phrase the user wants to replace, and what to replace it with
            phrase_index = input("\nInput the number of the phrase would you like to replace? : ")
            
            phrase_index = int(phrase_index)
            
            new_phrase = input("Please input your new phrase (Must be at least 5 words): ")
            
            # Checks the length of the new string
            new_phrase_by_word = new_phrase.split()
            
            if len(new_phrase_by_word) < 5:
                print("\nThat phrase is too short.")
                
                time.sleep(1)
            
            else:  # Replaces the old phrase with the new user-inputted phrase.
            
                phrase_list[phrase_index - 1] = new_phrase
                
                time.sleep(0.25)
                
                print("\nYour phrase has been changed successfully!")
                
                time.sleep(1)
                
                break
            
        except:  # Handles any errors that occur such as an input statement that can't be converted to int, or a statement that falls out of the bounds of the index of the list
            print("\nThat is not a valid option.")
        
    write_list_to_file(file_name, phrase_list)  # Updates the typing_test_phrases text file with the updated phrase











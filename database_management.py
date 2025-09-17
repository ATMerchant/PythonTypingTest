"""
This file creates functions that interact with the typing_test_user_info.csv file

Functions:
    -read_csv_to_dict_list(file_name):  
    -write_dict_to_csv(file_name, my_list)
    -read_single_dict_val(file_name, user_name, specified_key)
    -update_single_dict_val(file_name, user_name, specified_key, new_input)
    -account_verification(file_name)
    -account_deletion(file_name)

"""
import csv
import time

database_name = "typing_test_user_info.csv"  # Assigns the name of the typing_test_user_info csv file to a variable for quick use in function arguments


def read_csv_to_dict_list(file_name): 
    """

    Takes the csv file, and stores each line in a dictionary, with each dictionary stored in a list

    
    args:
    
        -file_name: The name of the file that is going to be traversed and converted into a list of dictionaries 
    
    returns:
    
        -account_data: A list of dictionaries with all of the values from the file with 
        the same name as file_name mapped to their corresponding keys ('USERNAME', 'PASSWORD', etc.)

    """
    
    with open(file_name, mode='r') as csv_file:  # Open csv file in read only mode
        
        csv_reader = csv.DictReader(csv_file) # Create a csv reader 
        
        account_data = []  # Creates empty list to store dictionaries with values from the csv file in 
        
        for row in csv_reader:  # Fills the list with each row of the csv file
            account_data.append(row)
        
    return account_data


def write_dict_to_csv(file_name, my_list):
    """

    Uses an already created list of dictionaries to rewrite and update the values in the csv file

    
    args:
    
        -file_name: The name of the file that is going to be traversed and updated
        based on a list of dictionaries
        
        -my_list: The list of dictionaries that will be used to update the file
        sharing same name as file_name
    
    returns:
    
        No return

    """
    
    with open(file_name, mode='w') as csv_file:  # Open csv file in write mode
    
        fieldnames = ['USERNAME', 'PASSWORD', 'WPM', 'ACCURACY']  # Creates a list with the csv title line fields
        
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)  # Creates a csv writer 
        
        writer.writeheader()  # Writes the header first, then moves to the next line to prevent header's deletion
        
        for item in my_list:  # Traverses my_list, updating each row in the csv file with the value from my_list
            writer.writerow(item)


def read_single_dict_val(file_name, user_name, specified_key):
    """

    Traverses through a list of dictionaries to return a value of a specified key
    that corresponds to a specific username
    
    args:
    
        -file_name: The name of the file that is going to be traversed and 
        converted into a list of dictionaries
        
        -user_name: The specified username that will be looked for in the 
        traversal of the account_data list
        
        -specified_key: The key corresponding to the value that will be returned
        (such as 'ACCURACY')
    
    returns:
    
        -item[specified_key]: The value corresponding to the key designated by 
        specified key in the same dictionary that contains the same username as 
        user_name
        
        -"DATA NOT FOUND": Indicates to the user that no dictionary was found with
        the same username that they specified in user_name
    """
    
    account_data = read_csv_to_dict_list(file_name)  # Calls an external function to fill a list with dictionaries
    
    for item in account_data:  # Iterates through each dictionary in account_data, and returns the specified value assigned to the key specified in the parameter.
        search_key = 'USERNAME'
        
        item_id = item[search_key]
        
        if item_id == user_name:  # Returns the value assigned to the specified_key in the list where the USERNAME value matched user_name
            return item[specified_key]

    return "DATA NOT FOUND."  # Let's the user know that user_name was not found in the list as a value for USERNAME


# Updates a single value in your list of dictionaries.
def update_single_dict_val(file_name, user_name, specified_key, new_input):
    """

    Updates a single value in a list of dictionaries created from the typing_test_user_info csv file

    
    args:
    
        -file_name: The name of the file that is going to be traversed and converted into a list of dictionaries 
        
        -user_name: The specified username that will be looked for in the 
        traversal of the account_data list
        
        -specified_key: The key corresponding to the value that will be updated
        (such as 'ACCURACY')
    
    returns:
    
        -"DATA NOT FOUND": Indicates to the user that no dictionary was found with
        the same username that they specified in user_name
        
        -Blank return: Just used to end the running of the function if the update
        is made successfully.

    """
    
    account_data = read_csv_to_dict_list(file_name)  # Creates list of dictionaries using external function
    
    
    for item in account_data: # Iterates through each dictionary in account_data
        
        if item['USERNAME'] == user_name: # Checks to see whether or not the username value is the same as user_name
            
            item.update({
                specified_key: new_input # Changes the value of the specified_key to equal the new_input parameter
            })
            
            write_dict_to_csv(file_name, account_data)  # Updates the typing_test_user_info csv file with the new information
            
            return
    
    return "DATA NOT FOUND"
    
    
def account_verification(file_name):
    """

    Allows the user to log into an account that has previously been created to access
    the rest of the program, or allows them to create a new account.

    
    args:
    
        -file_name: The name of the file that is going to be traversed and converted into a list of dictionaries 
    
    returns:
    
        -user_name: The username of the user that just logged into an account that
        had previously been created
        
        -new_user_name: The username of the user that just created a new account

    """
    
    username_availability = True  # Creates the username_availability variable to be used during creation of a new account

    while True:

        account_status = input("Do you have a PyType account? (Yes or No): ")
        
        account_data = read_csv_to_dict_list(file_name)  # Calls an external function to fill a list with dictionaries
    
    # If the user inputs that they have an account, they are prompted to enter their username and password
        if account_status.lower() == "yes":
            
            user_name = input("\nPlease input your username: ")
            
            password = input("Please input your password: ")
        
        # Finds the password in the same dictionary as the inputted username, and logs the user into the account based on whether or not the username and password correspond properly
            saved_password = read_single_dict_val(file_name, user_name, "PASSWORD")
            
            if saved_password == "DATA NOT FOUND.":
                print("\nUSERNAME NOT FOUND\n")
                
                time.sleep(0.5)
            
            elif password == saved_password:
                print ("\nUser Verified")
                
                time.sleep(0.5)
                
                print(f"Welcome {user_name}\n")
                
                time.sleep(0.5)
                
                return (user_name)
                
            else:
                print("\nINCORRECT PASSWORD\n")
                
                time.sleep(0.5)
    
    # If the user inputs that they do not have an account, they are prompted to input a new username and password to create an account
        elif account_status.lower() == "no":
            new_user_name = input("\nPlease input a new username: ")
            
            new_password = input("Please input a new password: ")
            
        # Traverses through account_data to see if the newly inputted username is already in use in the csv file, preventing the creation of the account if it is.
            for item in account_data:  # Iterates through each dictionary in account_data, and returns the specified value assigned to the key specified in the parameter.
                search_key = 'USERNAME'
                
                item_id = item[search_key]
                
                if item_id == new_user_name:
                    print("\nThat username is already taken.")
                    
                    time.sleep(1)
                    
                    username_availability = False

        # If the new username was not already found in the list, a new dictionary is created with the new username and password, as well as default values for WPM and ACCURACY; this is then added to the list of dictionaries and the csv file
            if username_availability == True:    
                new_user_dict = {
                    'USERNAME': new_user_name,
                    'PASSWORD': new_password,
                    'WPM': 'None',
                    'ACCURACY': 'None'
                }
                
                account_data.append(new_user_dict)
                
                write_dict_to_csv(database_name, account_data)
                
                print("\nYou have created your account successfully.")
                
                time.sleep(1)
                
                return (new_user_name)
    # If the user inputted something other than 'yes' or 'no', a message shows that that isn't a valid choice.
        else:
            print("\nThat is not a valid option.\n")
            


def account_deletion(file_name):
    """

    Allows the user to delete an account, and then log back into a different account

    
    args:
    
        -file_name: The name of the file that is going to be traversed and converted into a list of dictionaries 
    
    returns:
    
        -user_name: The username of the user that just logged into an account that
        had previously been created, or the username of the user that just created
        a new account

    """
    account_data = read_csv_to_dict_list(file_name)  # Calls an external function to fill a list with dictionaries
    
    deletion_attempt_loop = True  # Creates a variable to be used as a condition for a while statement

# As long as deletion_attempt_loop is True, the user can attempt to delete an account
    while deletion_attempt_loop == True:
        
        username_for_deletion = input("\nInput the username of the account you wish to delete: ")  
        
        password_for_deletion = input("Input the password of the account you wish to delete: ")
        
        data_index = 0  # Variable used to keep track of the index of each item in account_data
        
        for item in account_data:  # Iterates through each dictionary in account_data, and returns the specified value assigned to the key specified in the parameter.
            search_key = 'USERNAME'
            
            secondary_search_key = 'PASSWORD'
            
            search_value = item[search_key]
            
            secondary_search_value = item[secondary_search_key]
            
            data_index += 1
        
        # If the values assigned to the 'USERNAME' and 'PASSWORD' keys in item match search_value and secondary_search_value, item is removed from account_data
            if search_value == username_for_deletion:
                
                if secondary_search_value == password_for_deletion:
                    account_data.pop(data_index - 1)
                    
                    write_dict_to_csv(file_name, account_data)
                    
                    print("Account deleted successfully.\n")
                    
                    user_name = account_verification(file_name)  # User is prompted to log back in to account for possible deletion of the currently active account
                    
                    return user_name
            
            # If the password that the user entered did not correspond with the username, the user is asked whether or not they would like to try again to delete an account
                else:
                    print("\nIncorrect password.")
        
        # If the username that the user entered was not found within the list of dictionaries, the user is asked whether or not they would like to try again to delete an account
        print("\nThat user was not found.")
        
        while True:
            user_retry = input("\nWould you like to try again? (Yes or No): ")
            
            try:
                if user_retry.lower() == "yes":
                    deletion_attempt_loop = True
                    
                    break
                
                elif user_retry.lower() == "no":
                    deletion_attempt_loop = False
                    
                    break
                
                else:
                    time.sleep(0.5)
                    print("\nThat is an invalid option.")
                    time.sleep(0.5)
            
            except:
                time.sleep(0.5)
                print("\nThat is an invalid option.")
                time.sleep(0.5)


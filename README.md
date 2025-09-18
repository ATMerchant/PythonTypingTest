# PythonTypingTest
PyType is a simple yet effective command-line typing test application built with Python. It allows users to test their typing speed and accuracy, track their performance over time, and even customize the phrases used for the tests. This project demonstrates core Python skills, including file I/O, data manipulation with CSVs, and user-friendly command-line interface design.
Create and manage personal accounts with unique usernames and passwords. Your WPM (words per minute) and accuracy scores are saved to your profile for long-term tracking. The program allows you to customize your typing tests by adding, removing, or replacing the phrases used for the test. All user data, including login credentials and performance metrics, is stored in a typing_test_user_info.csv file, while the test phrases are kept in typing_test_phrases.txt. This ensures that your data is saved between sessions.
The project is structured into several Python files, each with a specific role:

main.py: This is the entry point of the application. It greets the user with a title screen, handles account verification (login or new account creation), and presents the main menu for user interaction.

functions.py: Contains the core logic for the typing test itself. This includes functions for calculating WPM and accuracy, displaying a countdown, and running the typing test loop.

database_management.py: Manages all interactions with the user data CSV file (typing_test_user_info.csv). This file handles reading, writing, and updating user information, as well as account creation, verification, and deletion.

phrase_management.py: This module handles all operations related to the typing test phrases stored in typing_test_phrases.txt. It includes functions for adding, removing, and replacing phrases in the list.

The application uses standard Python libraries like os, time, and random, along with the built-in csv module for handling data persistence. The modular design makes the codebase easy to understand and maintain.

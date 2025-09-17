# Project name: PyType Final Project
'''
Project Purpose: Allows the user to take a typing test in order to measure 
their accuracy and speed, that is saved according to a username and password.
'''
# Created/Revised: By Abishai Merchant
'''
Documentation reflection questions:

One thing that surprised me as I worked on my project was the simplicity of csv 
management. Since it was something I hadn't worked with before, I expected it to
be more difficult to actually learn and get functioning; however, over the course
of my time working on this project, I was able to get help from Nathan "Kyne" Starler,
who explained how to create various functions needed for csv management and manipulation,
as well as how they work. With this knowledge of boh how to create the functions,
as well as the knowledge of what makes the functions work, implementation of said 
functions and creation of new functions was relatively simple.

One challenge that I did experience while creating my project was figuring out how I wanted to calculate
accuracy, and then figuring out how to actually calculate it accurately. I had 
to account for various errors such as a user typing too many words, too few words,
too few characters in a word, too many spaces, and more in the calculation of
accuracy, which led to the creation of the accuracy checking system being relatively 
complicated, but also fairly thorough. If I had more time, I would look over my 
accuracy checking system, and see if there were any more factors that I could take
into account to make the process more thorough and accurate. If I could choose an 
adjective to describe my project, I would describe it as impressive. I was able
to impress myself because I was able to learn how to do coding for csv management,
which was unlike almost anything I had done before, and implement it properly into 
my code in a way that works efficiently and consistently.

'''


# Importing of modules
import os 
import time 
import random
import csv
from functions import *
from database_management import *
from phrase_management import *

py_type_title()

user_name = account_verification(database_name)

user_choice(database_name, user_name, phrase_file_name)

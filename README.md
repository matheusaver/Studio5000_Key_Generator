# Key generator for Allen Bradley RSLogix5000 PLC Software
This project is a key generator for Allen Bradley PLC using the RSLogix5000 software
The software receives an integer as input and generates a password based on an algorithm. This password is saved in two files, one to be used in Allen Bradley's RSLogix5000 software and the other a log file for verification purposes only.

## Window preview in Windows 11

![Studio5000_Key_Generator](preview.png)
![Studio5000_Key_Generator](key.png)

## Folder and files after key creation
![Studio5000_Key_Generator](folder.png)

## Installation and Use
1. Clone the code.
2. Than run it: `python3 key_generator.py`

## Description:
The software opens a window where you must enter the serial number of the machine for which you want to create an access key.
By entering the serial number and pressing the `Generate Key` button, the software creates a password based on a predefined algorithm.
A folder is also created in the same directory as the program, containing two files:
The first, called `sk.dat`, will be used in the RSLogix5000 software to lock or unlock the PLC program being worked on.
The second, called `keylog.txt`, contains all the information and the date the password was generated.
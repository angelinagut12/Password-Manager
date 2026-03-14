# Password Manager

## Overview

This is a command-line Password Manager application written in Python.
It allows users to securely manage their login credentials for different services.

The application supports:

- Master account creation and login authentication
- Adding service passwords
- Viewing saved passwords
- Delete saved passwords
- Generating secure passwords
- Saving data to a CSV file 
- Loading saved data when the application starts

---

## Setup Instructions

1. Ensure Python 3 is installed.
2. Place both files (password_manager.py, pw_app.py) in the same directory.
3. Open a terminal in that directory.
4. Run the application: python3 pw_app.py

---

## Usage Instructions

1. On first run:
  - Press Enter to use default CSV filename or enter desired filename.
  - Create a master username and password.
2. Login using the master credentials.
3. Enter the number of the menu option you want to use. The menu options:
  - 1. View Passwords - view existing passwords that have been saved.
  - 2. Add Password - add a new password for a service you define.
  - 3. Delete Password - delete a password by entering the service name.
  - 4. Exit - saves the data and closes the application.

---

## Author

Angelina Race

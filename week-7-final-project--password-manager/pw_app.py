from password_manager import PasswordManager
import random
import string
import csv
import os

def create_master_account(pm, unauthorized_chars=None):
  """Create the master account."""
  global master_username, master_password
  print("\n ---First Time Setup: Create Master Account ---")

  while True:
    master_username = input("Create master username: ").strip()
    if master_username:
      break
    print("Username cannot be empty")
  while True:
    master_password = input("Create master password: ").strip()
    if master_password:
      break
    print("Password cannot be empty.")
  try:
    pm.set_master_credentials(master_username, master_password, unauthorized_chars)
    print("master account created.\n")
  except ValueError as e:
      print(f"{e}\n")
      create_master_account(pm, unauthorized_chars)

def login(pm):
  """Prompt the user for their master username and password and authenticate."""
  global master_username, master_password
  print("\n --- Login ---")
  attempts = 3

  while attempts > 0 :
    username = input("Master username: ").strip()
    password = input("Master password: ").strip()

    if pm.verify_login(username, password):
      print("Login successful.\n")
      return True

    attempts -= 1
    if attempts > 0:
      print(f"Incorrect. Attempts remaining: {attempts}")
  print("Too many failed attemps. Exiting.")
  return False
      
#------MAIN------

def main():
  pm = PasswordManager()
  unauthorized_chars = [",","="," "]
  filename = input(f"Enter CSV filename (Press Enter for default):").strip()
  if filename == "" :
    filename = pm.default_csv_filename
  pm.load_from_csv(filename)

  if not pm.has_master_credentials():
    create_master_account(pm, unauthorized_chars)

  # -- Require login prior to access--
  if not login(pm):
    return

  while True:
    print("Password Manager Menu")
    print("1. View Password")
    print("2. Add Password")
    print("3. Delete Password")
    print("4. Exit")

    selection = input("Select an option: ").strip()

    if selection == "1":
      print("--Saved Passwords--")
      passwords = pm.get_all_entries()

      if not passwords:
        print("No passwords saved \n")

      else:
        for service, creds in passwords.items():
          print(f"Service: {service}")
          print(f"Username: {creds['username']}")
          print(f"Password: {creds['password']}")
        print("")

    elif selection == "2":
      print("--Add Password--")
      service  = input("Service name: ").strip()
      username = input("Username: ").strip()

      if not service or not username:
        print("Service name and username are required.\n")
        continue
      
      generate = input("Would you like to generate a password? [Y/n]: ").strip().lower()
      if generate == "":
        generate = "y"

      if generate in ("y", "yes"):
        length_input = input("Length (Default 8): ").strip() 
        if length_input == "":
          length = 8
        else:
          try:
            length = int(length_input)
          except ValueError:
            print("Length must be a number.\n")
            continue

        if length < 1:
          print("length must be at least 1.\n")
          continue
        inc_numbers = input("Include numbers [Y/n]: ")
        if inc_numbers == "":
          inc_numbers = "y"
        include_numbers = inc_numbers in ("y", "yes")

        inc_symbols = input("include symbols [Y/n]: ").strip().lower()
        if inc_symbols == "":
          inc_numbers = "y"
        include_symbols = inc_symbols in ("y", "yes")

        password = pm.generate_password(length, include_numbers, include_symbols, unauthorized_chars)
        if password is None:
          print("Could not generate a password with those settings.\n")
          continue

        print(f"Generated password: {password}")
      else:
        password = input("Password: ").strip()
      
      if not password:
        print("Password cannot be empty.\n")
        continue
      try:
        pm.add_entry(service, username, password, unauthorized_chars)
        print("Saved.\n")
      except ValueError as e:
        print(f"{e}\n")

    elif selection == "3":
      print("--Delete Password--")
      service = input("Service name to delete: ").strip()

      if pm.delete_entry(service):
        print("Deleted.\n")
      else: 
        print("Service not found.\n")

    elif selection == "4":
      print("Exiting")
      pm.save_to_csv(filename)
      break

    else:
      print(" Invalid option\n")
      
if __name__ == "__main__":
  main()

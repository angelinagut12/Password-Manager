import random
import string
import csv
import os

class PasswordManager:
  """ 
  Manages master credentials and service passwords, 
  including CSV loading and saving and password generation.
  """
  default_csv_filename = "passwords.csv"

  def __init__(self):
    """Set default values."""
    self._master_username = None
    self._master_password = None
    self._entries = {}

  def has_master_credentials(self):
    """Checks if master credentials is already set."""
    return self._master_username is not None and self._master_password is not None

  def set_master_credentials(self, username, password, unauthorized_chars=None):
    """Set the master credentials and check for unauthorized characters."""
    if not username or not password:
      raise ValueError("Master username and password cannot be empty.")

    if unauthorized_chars:
      for char in unauthorized_chars:
        if char in password:
          raise ValueError(f"Password cannot contain: '{''.join(unauthorized_chars)}'")
    
    self._master_username = username
    self._master_password = password

  def verify_login(self, username, password):
    """Verify crenditials match."""
    return username == self._master_username and password == self._master_password

  def add_entry(self, service, username, password, unauthorized_chars=None):
    """Add a service password entry and check for unauthorized characters."""
    if not service or not username or not password:
      raise ValueError("Service, username, and password cannot be empty.")

    if unauthorized_chars:
      for char in unauthorized_chars:
        if char in password:
          raise ValueError(f"Password cannot contain: '{''.join(unauthorized_chars)}'")
    
    self._entries[service] = {
      "username": username,
      "password": password
    }

  def delete_entry(self, service):
    """Delete a service password entry. Returns True if removed, otherwise False."""
    if service in self._entries:
      del self._entries[service]
      return True
    return False

  def get_all_entries(self):
    """Return all service password entries."""
    return self._entries

  def generate_password(self, length=8, include_numbers=True, include_symbols=True, unauthorized_chars=None):
    """Generate a password using the requested parameters."""
    if length < 1:
      return None #error message
    chars = string.ascii_letters

    if include_numbers:
      chars += string.digits
    if include_symbols:
      chars += string.punctuation

    # Remove any unauthorized characters
    if unauthorized_chars:
      for bad in unauthorized_chars:
        chars = chars.replace(bad,"")
    return "".join(random.choice(chars) for _ in range(length))

  def load_from_csv(self, filename):
    """Load the CSV file specified."""
    self._master_username = None
    self._master_password = None
    self._entries = {}

    if not os.path.exists(filename):
      return
    
    with open(filename, "r", newline="", encoding="utf-8") as f:
      reader = csv.DictReader(f)
      rows = list(reader)
    
    if not rows:
      return

    master_row = rows[0]
    self._master_username = (master_row.get("master_username") or "").strip() or None
    self._master_password = (master_row.get("master_password") or "").strip() or None

    for row in rows[1:]:
      service = (row.get("service") or "").strip()
      username = (row.get("username") or "").strip()
      password = (row.get("password") or "").strip()

      if service and username and password:
        self._entries[service] = {"username": username, "password": password}

  def save_to_csv(self, filename):
    """Save the data to the CSV specified."""
    if not self.has_master_credentials():
      return

    fieldnames = ["master_username", "master_password", "service", "username", "password"]

    with open(filename, "w") as output_file:
      writer = csv.writer(output_file, lineterminator="\n")
      writer.writerow(fieldnames)
      writer.writerow([
        self._master_username,
        self._master_password,
        "",
        "",
        "",
      ])

      # Now save the service passwords if any.
      for service, creds in self._entries.items():
        writer.writerow([
          "",
          "",
          service,
          creds["username"],
          creds["password"]
        ])    
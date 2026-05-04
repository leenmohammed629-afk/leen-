import os
import subprocess
user_input = input("Enter a command to run: ")
os.system(user_input) # هذه ثغرة خطيرة (Command Injection)
USERNAME = "admin"
PASSWORD = "12345" # هذه ثغرة (Hardcoded Credentials)
subprocess.call("ls -la", shell=True)

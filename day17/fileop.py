'''
Task 2: File Operations with Exception Handling Write a program that:
● Reads data from a text file
● Handles FileNotFoundError, PermissionError, and IOError
● Creates the file if it doesn't exist
● Logs errors to a separate error log file
'''
# if __main__=="__main__":
import datetime

filename = "data.txt"
error_log = "error_log.txt"

try:
    # Try to open the file for reading
    with open(filename, "r") as file:
        data = file.read()
        print("File contents:\n", data)

except FileNotFoundError:
    # If file doesn't exist, create it
    print(f"{filename} not found. Creating new file.")
    with open(filename, "w") as file:
        file.write("This is a new file.\n")

except PermissionError as e:
    # Log permission errors
    with open(error_log, "a") as log:
        log.write(f"{datetime.datetime.now()}: PermissionError - {e}\n")
    print("Permission denied. Error logged.")

except IOError as e:
    # Log other I/O errors
    with open(error_log, "a") as log:
        log.write(f"{datetime.datetime.now()}: IOError - {e}\n")
    print("I/O error occurred. Error logged.")

else:
    print("File read successfully.")

finally:
    print("Program finished.")






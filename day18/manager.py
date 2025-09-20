'''
Task 5: Context Managers and Exceptions Create a custom context manager for database
connections that:
● Handles connection errors
● Ensures proper cleanup in finally block
● Implements __enter__ and __exit__ methods
● Demonstrates exception propagation and suppression
'''
class DatabaseConnection:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connected = False

    def __enter__(self):
        if self.db_name == "invalid":
            print("Connection failed!")
            return None
        self.connected = True
        print(f"Connected to {self.db_name}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.connected:
            print(f"Closed {self.db_name}")
        if exc_type:
            print("Error:", exc_val)
            if exc_type is ValueError:
                print("ValueError suppressed")
                return True

print("\nNormal:")
with DatabaseConnection("mydb") as db:
    print("Do work")

print("\nConnection error:")
with DatabaseConnection("invalid") as db:
    print("db is", db)

print("\nException propagate:")
try:
    with DatabaseConnection("mydb") as db:
        raise RuntimeError("fail")
except RuntimeError:
    print("RuntimeError propagated")

print("\nException suppressed:")
with DatabaseConnection("mydb") as db:
    raise ValueError("bad value")
print("Continues after suppression")
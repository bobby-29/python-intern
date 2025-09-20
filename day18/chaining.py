'''
Task 6: Exception Chaining and Re-raising Build a data processing pipeline that:
● Uses raise...from for exception chaining
● Implements exception wrapping (catching low-level exceptions and raising high-level
ones)
● Logs exception tracebacks with traceback module
● Demonstrates raise without arguments for re-raising
'''
# if __name__== "__main__":
data = ["10", "0", "abc"]

for item in data:
    try:
        try:
            num = int(item)         
        except ValueError as e:
            raise RuntimeError("Conversion error") from e   

        try:
            print(100 / num)        
        except ZeroDivisionError:
            print("ZeroDivisionError! Re-raising...")
            raise                   

    except Exception as e:
        print("Error:", e)          
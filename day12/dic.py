'''
3. Dictionaries – Key-Value Operations
○ Create a dictionary student with keys: name, age, grade.
○ Access the grade.
○ Add a new key email with value "student@example.com".
○ Remove the age key.
'''
if __name__== "__main__": 
    # Create dictionary
    student = {
        "name": "Alice",
        "age": 20,
        "grade": "A"
    }
    # Access the grade
    print("Grade:", student["grade"])

    # Add new key email
    student["email"] = "alice234@gmail.com"
    print("After adding email:", student)

    # Remove the age key
    student.pop("age")
    print("After removing age:", student)
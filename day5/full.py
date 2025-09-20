'''
14. Given first_name = "John" and last_name = "Doe" , create a full_name variable using:
String concatenation with +
String formatting with f-strings
The .format() method
'''




first_name = "John"
last_name = "Doe"

# 1. String concatenation with +
full_name_concat = first_name + " " + last_name
print("Concatenation:", full_name_concat)

# 2. String formatting with f-strings
full_name_fstring = f"{first_name} {last_name}"
print("F-string:", full_name_fstring)

# 3. Using .format() method
full_name_format = "{} {}".format(first_name, last_name)
print(".format() method:", full_name_format)




# if __name__ == "__main__ " missing here
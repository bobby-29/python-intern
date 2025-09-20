'''
Addition of string
and integer using explict conversion.
'''
# if __name__=="__main__":
num_string = '12'
num_integer = '23'
print ("Data type of num_string before Type casting :", type (num_string))

# Explict type conversion.
num_string = int(num_string)

print("Data type of num_string after Type Casting:",type(num_string))

num_sum = num_integer + num_string

print("Sum:",num_sum)
print("Data type of num_sum:",type(num_sum))
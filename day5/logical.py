'''
Comparison and Logical Operations
11. Write expressions that evaluate to True or False :
Check if 25 is greater than 20 AND less than 30
Check if a string "Python" contains more than 5 characters
Check if 10 is divisible by both 2 and 5
'''
# and =  &&
# or = |

if __name__ == "__main__":
 # Check if 25 is greater than 20 AND less than 30
    expr1 =( 25 > 20) and (25 < 30)
    print("25 > 20 AND 25 < 30:", expr1)

 # Check if the string "Python" contains more than 5 characters
    text = "Python"
    expr2 = len(text) > 5
    print('"Python" has more than 5 characters:', expr2)

 # Check if 10 is divisible by both 2 and 5
    expr3 = (10 % 2 == 0) and (10 % 5 == 0)
    print("10 divisible by both 2 and 5:", expr3)
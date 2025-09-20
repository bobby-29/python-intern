'''
 25. Simple Interest Calculator: Ask the user for principal amount, interest rate, and time period, then
 calculate and display the simple interest using the formula: SI = (P × R × T) / 100
'''
# simple Interest calculator 
# Taking input from user
if __name__ == "__main__":

    p = float(input("Enter the principle amount: "))
    R = float(input("Enter the rate amount: "))
    T = float (input("Enter the rate amount: "))

    # calculating simple intrest
    SI = (p * R * T) / 100

    # displaying result
    print("The simple intrest is:", SI)
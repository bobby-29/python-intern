'''
22. Write a program that asks the user to enter three test scores, then calculates and displays:
The average score
Letter grade (A: 90+, B: 80-89, C: 70-79, D: 60-69, F: <60)
'''

if __name__ == "__main__":
    # Ask user for three test scores
    score1 = float(input("Enter first test score:"))
    score2 = float(input("Enter second test score:"))
    score3 = float(input("Enter third test score:"))

    # calculate average
    # average = (score1 + score2+score3) / 3
    
    #Determine letter grade
    # if average >= 90:
    grade = "A"
elif aver >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "f"

    # Display results
    print(f"\n average score: {average: ,2f}")
    print(f"letter Grade: {grade}")
    
        


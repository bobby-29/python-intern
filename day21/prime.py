'''
9. Prime number check 
Write a function is_prime(n) that returns True if the number is prime and False 
otherwise. Use it to print all prime numbers between 1 and 50.
'''
def is_prime(n):
    if n < 2: #prime start from 2
        return False
    for i in range(2, int(n**0.5) + 1): #chech division 
        if n % i == 0:
            return False
        return True

if __name__ == "__main__":
    # print prime between 1 and 50
    for num in range(1, 51):
        if is_prime(num):
            print(num, end="")


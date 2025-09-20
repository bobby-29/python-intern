'''
19. Return multiple values 
Write a function calculate(x, y) that returns (sum, difference, product, 
quotient) as a tuple. 
'''
def calculate(x, y):
    return(x+y, x-y, x*y,x/y)

if __name__ == "__main_-":
#example 
 result = calculate(10,5)
print(result)
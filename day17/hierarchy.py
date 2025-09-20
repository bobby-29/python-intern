'''
Task 4: Exception Hierarchy Build a banking system with custom exception hierarchy:
class BankError(Exception): pass
class InsufficientFundsError(BankError): pass
class InvalidAccountError(BankError): pass
class TransactionLimitError(BankError): pass
'''
# Custom Exceptions
class BankError(Exception): pass
class InsufficientFundsError(BankError): pass
class InvalidAccountError(BankError): pass
class TransactionLimitError(BankError): pass

# Accounts
accounts = {"1001": 5000, "1002": 3000}

# Simple transaction
if __name__ == "__main__":

    try:
        acc = input("Account number: ")
        if acc not in accounts:
            raise InvalidAccountError("Invalid account!")

        amt = float(input("Withdraw amount: "))
        if amt > accounts[acc]:
            raise InsufficientFundsError("Insufficient funds!")
        if amt > 2000:
            raise TransactionLimitError("Exceeds transaction limit!")

    except BankError as e:
        print("Error:", e)
    else:
        accounts[acc] -= amt
        print("Transaction successful! Balance:", accounts[acc])
    finally:
        print("Thank you!")
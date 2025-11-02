# Banking system

def create_account(account_id, initial_balance=0):
    """Create a new bank account with a given ID and initial balance."""
    return {
        'account_id': account_id,
        'balance': initial_balance,
        'transactions': []
    }
    
def deposit(account, amount):
    """Deposit a specified amount into the account."""
    if amount <= 0:
        raise ValueError("Deposit amount must be positive.")
    account['balance'] += amount
    account['transactions'].append({'type': 'deposit', 'amount': amount})
    return account['balance']

def withdraw(account, amount):
    """Withdraw a specified amount from the account."""
    if amount <= 0:
        raise ValueError("Withdrawal amount must be positive.")
    if amount > account['balance']:
        raise ValueError("Insufficient funds.")
    account['balance'] -= amount
    account['transactions'].append({'type': 'withdraw', 'amount': amount})
    return account['balance']

def get_balance(account):
    """Return the current balance of the account."""
    return account['balance']

def get_transaction_history(account):
    """Return the transaction history of the account."""
    return account['transactions']

# Main program loop   
working =  True

while working:
    print("Welcome to the Banking System")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Exit")
    
    choice = input("Please select an option (1-6):")
    
    if choice == '1':
        account_id = input("Enter account your name: ")
        initial_balance = float(input("What is your starting deposit: £"))
        my_account = create_account(account_id, initial_balance)
        print(f"Account created for {account_id} with balance £{initial_balance}")
        
    elif choice == '2':
        amount = float(input("Enter deposit amount: "))
        new_balance = deposit(my_account, amount)
        print(f"Deposited £{amount}. New balance is £{new_balance}")
        
    elif choice == '3':
        amount = float(input("Enter withdrawal amount: "))
        new_balance = withdraw(my_account, amount)
        print(f"Withdrew {amount}. New balance is {new_balance}")
        
    elif choice == '4':
        balance = get_balance(my_account)
        print(f"Current balance is £{balance}")
        
    elif choice == '5':
        history = get_transaction_history(my_account)
        print(f"Transaction History:")
        for transaction in history:
            print(transaction)
            
    elif choice == '6':
        working = False
        print(f"Thank you for using Adelmar's Banking System. Goodbye!")
        
    else:
        print(f"Invalid option. Please try again.")
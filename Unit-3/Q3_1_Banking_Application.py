# Name: Riya Rani
# Roll No: RU-25-11190
# Unit: 3
# Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, balance=0):
        self._acc_no = acc_no
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate(acc_no):
        return acc_no.isdigit() and len(acc_no) == 10

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited " + str(amount))
            print("Deposit successful")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn " + str(amount))
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transfer " + str(amount))
            other.history.append("Received " + str(amount))
            print("Transfer successful")
        else:
            print("Transfer failed")

    def show_balance(self):
        print("Account:", self._acc_no)
        print("Balance:", self.__balance)

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate

accounts = {}

while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Show Balance")
    print("6. Update Interest Rate")
    print("7. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        acc = input("Enter 10 digit account number: ")
        if BankAccount.validate(acc) and acc not in accounts:
            accounts[acc] = BankAccount(acc)
            print("Account created")
        else:
            print("Invalid or duplicate account")

    elif ch in [2, 3, 5]:
        acc = input("Enter account number: ")
        if acc not in accounts:
            print("Account not found")
            continue

        if ch == 2:
            accounts[acc].deposit(float(input("Amount: ")))
        elif ch == 3:
            accounts[acc].withdraw(float(input("Amount: ")))
        else:
            accounts[acc].show_balance()

    elif ch == 4:
        a = input("Sender account: ")
        b = input("Receiver account: ")
        if a in accounts and b in accounts:
            accounts[a].transfer(
                accounts[b], float(input("Amount: "))
            )
        else:
            print("Account not found")

    elif ch == 6:
        rate = float(input("New interest rate: "))
        BankAccount.update_rate(rate)
        print("Rate updated")

    elif ch == 7:
        break

print("Total accounts:", BankAccount.total_accounts)

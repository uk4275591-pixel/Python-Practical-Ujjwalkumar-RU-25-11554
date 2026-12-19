# Name: Ujjwal Kumar
# Roll Number: RU-25-11554
# Unit: 3 | Question: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, account_no, balance=0):
        if not self.validate_account(account_no):
            raise ValueError("Account number must contain at least 4 digits.")
        self._account_no = account_no
        self.__balance = float(balance)
        self.history = ["Account opened"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(number):
        return str(number).isdigit() and len(str(number)) >= 4

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0 or amount > self.__balance:
            print("Invalid amount or insufficient balance.")
            return
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append(f"Transferred {amount:.2f} to {other._account_no}")
            other.history.append(f"Received {amount:.2f}")
        else:
            print("Transfer failed.")

    def show(self):
        print("Account:", self._account_no, "| Balance:", round(self.__balance, 2))
        print("History:", self.history)

    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate

accounts = {}
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Show 6.Update interest 0.Exit")
    choice = input("Choice: ")
    if choice == "0":
        break
    try:
        if choice == "1":
            number = input("Account number: ")
            accounts[number] = BankAccount(number, float(input("Opening balance: ")))
            print("Account created.")
        elif choice in ("2", "3", "5"):
            number = input("Account number: ")
            account = accounts[number]
            if choice == "2": account.deposit(float(input("Amount: ")))
            elif choice == "3": account.withdraw(float(input("Amount: ")))
            else: account.show()
        elif choice == "4":
            source, target = input("From account: "), input("To account: ")
            accounts[source].transfer(accounts[target], float(input("Amount: ")))
        elif choice == "6":
            BankAccount.update_interest_rate(float(input("New rate: ")))
            print("Interest rate:", BankAccount.interest_rate)
        else:
            print("Invalid choice.")
    except (KeyError, ValueError) as error:
        print("Error:", error)
print("Total accounts:", BankAccount.total_accounts)

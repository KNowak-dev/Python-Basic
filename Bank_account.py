
class BankAccount:
    def __init__(self, account_number_: str, name_: str, surname_: str, account_balance_: float):
        self.account_number = account_number_
        self.name = name_
        self.surname = surname_
        self.account_balance = account_balance_
        
    def deposit(self, amount_: float):
        
        if amount_ <= 0:
            return "Wpłacana kwota musi być większa od 0."
        
        self.account_balance += amount_ - (amount_/100) * 2

        print("Stan konta po wpłacie wynosi:", self.account_balance)

        return self.account_balance

    def withdraw(self, cash_withdrawal_: float):

        if cash_withdrawal_ <= 0:
            return "Wypłacana kwota musi być liczbą dodatnią."

        if cash_withdrawal_ > self.account_balance:
            print("Nie możesz wypłacić określonej sumy pieniędzy. Brak wystarczających środków na koncie.")
        else:
            self.account_balance -= cash_withdrawal_

        print("Stan konta po wypłacie środków:", self.account_balance)

        return self.account_balance

    def change_ownership(self, new_name_: str, new_surname_: str):
        self.name = new_name_
        self.surname = new_surname_

        return f'Nowy właściciel konta: {self.name} {self.surname}'
    
    def display(self):
        return f"Informacje o koncie:\n Imię: {self.name} \n Nazwisko: {self.surname} \n Nr konta: {self.account_number} \n Stan konta: {self.account_balance}"
    

account_1 = BankAccount("1610405678321523000097812556", "Maciej", "Łągwa", 10000.56)

print(account_1.deposit(1500))

print(account_1.withdraw(230))

print(account_1.change_ownership("Kasia", "Nowicka"))

print(account_1.display())
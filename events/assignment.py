# Assignment 4
# ID: 22407052

# -------------------- QUESTION 1 --------------------
class BankAccount:
    def __init__(self, account_number, account_holder_name, balance=0.0):
        self.__account_number = account_number
        self.__account_holder_name = account_holder_name
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount.")
        else:
            self.__balance += amount
            print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient funds.")
        elif amount <= 0:
            print("Invalid withdrawal amount.")
        else:
            self.__balance -= amount
            print(f"Withdrawn: {amount}")

    def get_balance(self):
        return self.__balance

    def get_account_number(self):
        return self.__account_number


# -------------------- QUESTION 2 --------------------
class Student:
    def __init__(self, student_id, name, score):
        self.__student_id = student_id
        self.__name = name
        self.set_score(score)

    def set_score(self, score):
        if 0 <= score <= 100:
            self.__score = score
        else:
            print("Invalid score. Must be between 0 and 100.")
            self.__score = 0

    def get_score(self):
        return self.__score

    def get_grade(self):
        if self.__score >= 70:
            return "A"
        elif self.__score >= 60:
            return "B"
        elif self.__score >= 50:
            return "C"
        elif self.__score >= 45:
            return "D"
        else:
            return "F"


# -------------------- QUESTION 3 --------------------
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_annual_salary(self):
        return self.salary * 12


class FullTimeEmployee(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def calculate_annual_salary(self):
        return (self.salary * 12) + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, name, hours_worked, hourly_rate):
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_annual_salary(self):
        return self.hours_worked * self.hourly_rate * 12


# -------------------- QUESTION 4 --------------------
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start_engine(self):
        print(f"{self.brand} engine is starting...")


class Car(Vehicle):
    def start_engine(self):
        super().start_engine()
        print("Car engine started.")


class Motorcycle(Vehicle):
    def start_engine(self):
        super().start_engine()
        print("Motorcycle engine started.")


# -------------------- QUESTION 5 --------------------
from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCardPayment(Payment):
    def process_payment(self, amount):
        print(f"Processing credit card payment of {amount}")


class MobileMoneyPayment(Payment):
    def process_payment(self, amount):
        print(f"Processing mobile money payment of {amount}")


class BankTransferPayment(Payment):
    def process_payment(self, amount):
        print(f"Processing bank transfer of {amount}")


# -------------------- QUESTION 6 --------------------
class ATMOperations(ABC):
    @abstractmethod
    def withdraw(self, amount):
        pass

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def check_balance(self):
        pass


class BankATM(ATMOperations):
    def __init__(self):
        self.__balance = 0

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient funds")
        else:
            self.__balance -= amount
            print(f"Withdrew {amount}")

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount")
        else:
            self.__balance += amount
            print(f"Deposited {amount}")

    def check_balance(self):
        print(f"Balance: {self.__balance}")


# -------------------- TEST SCRIPT --------------------
print("----- TESTING -----")

# BankAccount
acc = BankAccount("123", "Kelly", 100)
acc.deposit(50)
acc.deposit(-10)
acc.withdraw(30)
acc.withdraw(500)
print("Balance:", acc.get_balance())

# Student
s = Student("001", "Ama", 85)
print("Grade:", s.get_grade())
s.set_score(120)

# Employees
ft = FullTimeEmployee("John", 2000, 500)
pt = PartTimeEmployee("Jane", 80, 10)
print("Full-time annual:", ft.calculate_annual_salary())
print("Part-time annual:", pt.calculate_annual_salary())

# Vehicle
c = Car("Toyota")
m = Motorcycle("Yamaha")
c.start_engine()
m.start_engine()

# Payments
payments = [CreditCardPayment(), MobileMoneyPayment(), BankTransferPayment()]
for p in payments:
    p.process_payment(100)

# ATM
atm = BankATM()
atm.deposit(200)
atm.withdraw(50)
atm.check_balance()
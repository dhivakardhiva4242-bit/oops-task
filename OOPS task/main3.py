#Question 3: Online Shopping Payment System

#Concepts: Abstraction + Inheritance + Polymorphism

#Create an abstract class Payment with:

#. Abstract method process_payment (amount).
#. Concrete method display_message() that prints "Payment Processing Started".

#Create three child classes:

#1. UPI
#Apply a 2% transaction charge
#2. CreditCard
#Apply a 5% transaction charge.
#3. NetBanking
#No transaction charge.

#Requirements:

#1. Each child class must implement process_payment ().
#2. Create objects for all payment methods.
#3. Call the same method using different objects.
#4. Display the final payment amount.

from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def process_payment(self, amount):
        pass

    def display_message(self):
        print("Payment Processing Started")


class UPI(Payment):
    def process_payment(self, amount):
        final_amount = amount + amount * 0.02
        print(f"UPI - Final Amount: ₹{final_amount:.2f}")


class CreditCard(Payment):
    def process_payment(self, amount):
        final_amount = amount + amount * 0.05
        print(f"Credit Card - Final Amount: ₹{final_amount:.2f}")


class NetBanking(Payment):
    def process_payment(self, amount):
        print(f"Net Banking - Final Amount: ₹{amount:.2f}")


payments = [UPI(), CreditCard(), NetBanking()]
amount = 1000

for payment in payments:
    payment.display_message()
    payment.process_payment(amount)
    print()

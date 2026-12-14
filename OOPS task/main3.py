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
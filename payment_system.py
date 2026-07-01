class Payment:
    def payment(self):
        print("Payment process")

class UPI(Payment):
    def payment(self):
        print("Payment using UPI")

class CreditCard(Payment):
    def payment(self):
        print("Payment using Credit Card")

# Create Objects
p = Payment()
u = UPI()
c = CreditCard()

# Call Methods
p.payment()
u.payment()
c.payment()
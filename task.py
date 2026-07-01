class Payment:
    def pay(self):
        print("Payment process")

class UPI(Payment):
    def pay(self):
        print("Payment using UPI")

# Create Objects
p = Payment()
u = UPI()

# Call Methods
p.pay()
u.pay()
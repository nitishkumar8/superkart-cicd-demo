
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def payment(amount, tax):
    return amount + tax

if __name__ == "__main__":
    print("Python application started")
    print("Addition:", add(10, 20))
    print("Subtraction:", subtract(20, 10))
    print("Multiplication:", multiply(10, 20))
    print("Payment:", payment(100, 10))

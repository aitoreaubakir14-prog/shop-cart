from models import Product
assert Product("A", 100, 3).total() == 300
assert Product("B", 100, 0).total() == 0
print("OK")

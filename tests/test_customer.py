
from models.customer import Customer

customer = Customer("C1001", "Aarav")

print("TEST 1: Create customer")
print("Customer ID:", customer.customer_id)
print("Name:", customer.name)

print("\nTEST 2: Convert customer to dictionary")
customer_data = customer.to_dict()
print(customer_data)

print("\nTEST 3: Create customer from dictionary")
new_customer = Customer.from_dict(customer_data)

print("Customer ID:", new_customer.customer_id)
print("Name:", new_customer.name)

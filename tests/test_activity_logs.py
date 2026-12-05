
from modules.activity_logs import ActivityLogs

logs = ActivityLogs(capacity=3)

print("TEST 1: Add activities")
logs.log_activity("PRODUCT_ADDED", "Wireless Mouse added")
logs.log_activity("CART_UPDATED", "Customer C1001 updated cart")
logs.log_activity("ORDER_PLACED", "Order ORD1001 placed")

print(logs.get_all_logs())

print("\nTEST 2: Latest activity")
print(logs.get_latest_log())

print("\nTEST 3: Capacity limit")
logs.log_activity("PRODUCT_DELETED", "Keyboard deleted")

print("Log count:", logs.get_log_count())
print("Remaining logs:")

for log in logs.get_all_logs():
    print(log["action"], "-", log["details"])

print("\nTEST 4: Clear logs")
logs.clear_logs()
print(logs.get_log_count())
print(logs.get_all_logs())

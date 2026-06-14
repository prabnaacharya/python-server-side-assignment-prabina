# Task 7: Read Product Details from a JSON File
import json
with open("python-server-side-assignment-prabina-main\product.json", "r") as file:
    product = json.load(file)
print("\n----- Product Details -----")
print("Name     :", product[0]["name"])
print("Price    :", product[0]["price"])
print("Quantity :", product[0]["quantity"])
print("Name     :", product[1]["name"])
print("Price    :", product[1]["price"])
print("Quantity :", product[1]["quantity"])
print("Name     :", product[2]["name"])
print("Price    :", product[2]["price"])
print("Quantity :", product[2]["quantity"])
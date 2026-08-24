# sample_code.py
import os

def calculate_user_total(user_id, price, tax):
    # Bug: tax is string concatenated if passed incorrectly
    total = price + tax
    print("User ID is: " + str(user_id))
    
    # Security Flaw: hardcoded secret
    api_key = "sk_live_992138120391203" 
    
    # Inefficient loop
    items = [1, 2, 3, 4, 5]
    new_items = []
    for i in items:
        new_items.append(i * 2)
        
    return total
import json
 
def load_policies():
    try:
        with open("policy.json", "r") as file:
            return json.load(file)
 
    except FileNotFoundError:
        print("Policy file not found!")
        return []
 
    except json.JSONDecodeError:
        print("Invalid JSON format!")
        return []
policy_data = load_policies()
print(len(policy_data))
# policies = [
#     {
#         "policy_number": "POL1001",
#         "customer_name": "Ravi",
#         "policy_type": "Health",
#         "premium": 30000,
#         "active": True
#     },
#     {
#         "policy_number": "POL1002",
#         "customer_name": "Kumar",
#         "policy_type": "Motor",
#         "premium": 20000,
#         "active": True
#     }
# ]

# with open("policy.json", "w") as file:
#     json.dump(policies, file, indent=4)

# print("Policy saved successfully!")

# with open("policy.json", "r") as file:
#     policy_data = json.load(file)

# print("Retrieved Policy:")
# print(policy_data)
# print(type(policy_data))

# print("Policy Number:", policy_data[0]["policy_number"])
# print("Customer Name:", policy_data[0]["customer_name"])
# print("Premium:", policy_data[0]["premium"])
# print("Active:", policy_data[0]["active"])

# policy_data[0]["premium"] = 30000

# # Save updated policy back to JSON file
# with open("policy.json", "w") as file:
#     json.dump(policy_data, file, indent=4)

# with open("policy.json", "r") as file:
#     policy_data = json.load(file)
 
# for policy in policy_data:
#     print("Policy Number:", policy["policy_number"])
#     print("Customer:", policy["customer_name"])
#     print("Premium:", policy["premium"])
#     print("-------------------")


# with open("policy.json", "w") as file:
#     json.dump(policy_data, file, indent=4)

# print("append working successfully")
# try:
#     with open("policy.json", "r") as file:
#         policy_data = json.load(file)
#     print(policy_data)
# except FileNotFoundError:
#     print("file not found")
# except json.JSONDecodeError:
#     print("invalid not found")
# # search_number = "POL1001"

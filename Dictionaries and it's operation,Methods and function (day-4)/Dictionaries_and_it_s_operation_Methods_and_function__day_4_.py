#dictionaries in python 

groceries={
    "item1":"milk",
    "item2":"rice",
    "item3":"milk powder"
    }
print(groceries)

#accessing of Dictionaries
print("------accessing--------")
print(groceries["item1"])


#get() to avoid key error
print("------get()__________")
print(groceries.get("item4","Not found"))

print("adding.....")
groceries["item4"]="chips"
print(groceries)

print("updating")
groceries["item1"]="cow milk"
print(groceries)

#removing key in dictionary
print("-------function---------")
groceries.pop("item1")
print(groceries)

del groceries["item3"]
print(groceries)

#method in dictionary
print("-------methods-------")
print(groceries.keys())
print(groceries.values())
print(groceries.items())

#update : update in dictionary with another dictionary
groceries1={"item5":"juice",
            "item6":"dish washer"
            }
groceries.update(groceries1)
print(groceries)



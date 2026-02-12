store_items = [
{  
        "name": "unicorn",
        "price": "6 dollars",
        "department": "low tier adopt me pet",
        "description" : "A beautiful pony in adopt me."
    },

{
        "name": "evil unicorn",
        "price": "67 dollars",
        "department": "high tier adopt me pet.",
        "description" : "a red and black version of the unicorn."
    },

{

      "name":"bat dragon",
      "price": "6767 dollars",
      "department" :"super high tier adopt me pet.",
      "description":"a bat and a dragon together, rarest pet in adopt me."
    }

]

print("Welcome to the adopt me pet store!")
for index, item in enumerate(store_items):
    print(index, ":", item["name"])
    print(index, ":", item["price"])
    print(index, ":", item["department"])
    print(index, ":", item["description"])


buy = (input("Select a new friend to buy!"))


if buy == ("2"):
    print(store_items[2]["name"])
    print(store_items[2]["price"])
    print(store_items[2]["department"])
    print(store_items[2]["description"])

elif buy == ("0"):
    print(store_items[0]["name"])
    print(store_items[0]["price"])
    print(store_items[0]["department"])
    print(store_items[0]["description"])
else:
    buy == ("1")
    print(store_items[1]["name"])
    print(store_items[1]["price"])
    print(store_items[1]["department"])
    print(store_items[1]["description"])    

confirm = (input("Are you sure you want to purchase, yes or no?"))
if confirm == ("yes"):
    print("Thank you for your purchase!")
    print(index, ":", item["name"])
else:
    print("Taking you back to the store, select a new friend!")
    for index, item in enumerate(store_items):
     print(index, ":", item["name"])
    buy = (input("Select a new friend to buy!"))
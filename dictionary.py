store_items = [
{  
        "name": "unicorn",
        "price": 6,
        "description" : "A beautiful pony in adopt me."
    },

{
        "name": "evil unicorn",
        "price": 67,
        "description" : "a red and black version of the unicorn."
    },

{

      "name":"bat dragon",
      "price": 6767,
      "description":"a bat and a dragon together, rarest pet in adopt me."
    },
{
        "name": "Goose",
        "price": 20,
        "description" : "a cute exotic pet in adopt me."
    },
{
        "name": "Silly Duck",
        "price": 10,
        "description" : "a cute pet from the farm egg"
    },
{
        "name": "hedge hog",
        "price": 30,
        "description" : "a cute pet from the old christmas event"
    },
    {
        "name": "lamb",
        "price": 15,
        "description" : "A cute pet purchased with 250 robux."
    },
    {
        "name": "shadow dragon",
        "price": 3000,
        "description" : "purchased for 1000 robux, very rare!"
    }

]

print("Welcome to the adopt me pet store!")
for index, item in enumerate(store_items):
    print("Item#: ",index)
    print("\t", "Name: ", item["name"])
    print("\t", "Price: $", item["price"])
    print("\t", "Description: ", item["description"])


"""
more = (input("Please select a pet to learn more of"))
if more == ("input"):
    print(store_items[]["name"])
    print(store_items[]["price"])
    print(store_items[]["description"])
"""

""" elif more == ("0"):
    print(store_items[0]["name"])
    print(store_items[0]["price"])
    print(store_items[0]["description"])

elif more == ("1"):
    print(store_items[1]["name"])
    print(store_items[1]["price"])
    print(store_items[1]["description"]) """




start = True
cart = []
while start:
    buy = int(input("Select a new friend to buy! Type in item #"))
    print("Thank you for your purchase of", store_items[buy]["name"])
    cart.append(buy)
    finish = (input("Are you done shopping? Yes or No: "))
    if finish == "Yes":
        start = False
    else:
        start = True



print("Thank you for shopping!")
print("Here is your recipt:")
total = 0
for i in cart:
    print(store_items[i]["name"] , " $", store_items[i]["price"])
    total = total + store_items[i]["price"]
print("Your total is: $", total)




















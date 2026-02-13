store_items = [
{  
        "name": "unicorn",
        "price": "6 dollars",
        "description" : "A beautiful pony in adopt me."
    },

{
        "name": "evil unicorn",
        "price": "67 dollars",
        "description" : "a red and black version of the unicorn."
    },

{

      "name":"bat dragon",
      "price": "6767 dollars",
      "description":"a bat and a dragon together, rarest pet in adopt me."
    },
{
        "name": "Goose",
        "price": "20 dollars",
        "description" : "a cute exotic pet in adopt me."
    },
{
        "name": "Silly Duck",
        "price": "10 dollars",
        "description" : "a cute pet from the farm egg"
    },
{
        "name": "hedge hog",
        "price": "30 dollars",
        "description" : "a cute pet from the old christmas event"
    },
    {
        "name": "lamb",
        "price": "15 dollars",
        "description" : "A cute pet purchased with 250 robux."
    },
    {
        "name": "shadow dragon",
        "price": "3000 dollars",
        "description" : "purchased for 1000 robux, very rare!"
    },

]

print("Welcome to the adopt me pet store!")
for index, item in enumerate(store_items):
    print(index, ":", item["name"])




more = (input("Please select a pet to learn more of"))
if more == ("input"):
    print(store_items[]["name"])
    print(store_items[]["price"])
    print(store_items[]["description"])


""" elif more == ("0"):
    print(store_items[0]["name"])
    print(store_items[0]["price"])
    print(store_items[0]["description"])

elif more == ("1"):
    print(store_items[1]["name"])
    print(store_items[1]["price"])
    print(store_items[1]["description"]) """





buy = (input("Select a new friend to buy!"))


if buy == ("2"):
    print("thank you for your purchase of", store_items[2]["name"])
elif buy == ("0"):
    print("thank you for your purchase of",)
    print(store_items[0]["name"])

elif buy == ("1"):
    print("thank you for your purchase")
    print(store_items[1]["name"])
else:
    print("Please select one of the three options above.") 

""" 

finish = (input("Are you done shopping?"))
cart = []

while finish == ("no"): """


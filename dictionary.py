store_items = [
  {
        "name": "neon fly ride unicorn",
        "price": float(6.7),
        "department": "low tier adopt me pet",
        "description" : "A beautiful pony in adopt me."
    },

{
        "name": "neon fly ride evil unicorn",
        "price": int(67),
        "department": "high tier adopt me pet.",
        "description" : "a red and black version of the unicorn, high teir."
    },

 {

      "name":"mega fly ride bat dragon",
      "price": int(6767),
      "department" :"super high tier adopt me pet.",
      "description":"a bat and a dragon together, rarest pet in adopt me."
    }

]

print("Welcome to the adopt me pet store!")
buy = (input("Select a new friend to buy!"))


print(store_items[0]["name"])

print(store_items[1]["name"])

print(store_items[2]["name"])

if buy == ("mega fly ride bat dragon"):
    print(store_items[2]["name"])
    print(store_items[2]["price"])
    print(store_items[2]["description"])
    print(store_items[2]["department"])
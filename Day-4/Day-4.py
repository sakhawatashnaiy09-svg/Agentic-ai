# list is like a collection of items that can be of different data types, such as integers, strings, or even other lists. Lists are ordered, meaning that the items have a specific sequence, and they can be modified after creation. In Python, lists are defined using square brackets [] and items are separated by commas. For example:

# product = ["Earbuds" , "smart watch" , "laptop" , "charger "]
# print(product[0])
# print(product[1])
# print(product[2])
# print(product[3])
# # list update karna python
# product.append("mouse")
# print(product)
# product[0] = "Iphone 17 pro max "
# product.remove("laptop")
# print(product)
# append function is used to add an item at the end of the list
# for loop
# cars = ["BMW", "Audi", "Mercedes", "Toyota"]
# for car in cars:
#     print(car)

# Imagine Ashnaiy Express par people electronic open backend sa product ki list milti
# products = ["Earbuds", "Smart Watch", "Laptop", "Charger", "Mouse"]
# for item in products :
#     print("showing product:", item)
# ---------------------------------------------------------------------------------
# Tuple kia hota ha python mein list trah hi hota ha but jub ek dafa create hou tou yei immutable hojata ha iski value kabi change nahi houskti

# store_location = ("karchi" , "pakistan")
# print(store_location)

#  suppose Ashnaiy Express ka warehouse location karachi ha ap ek fixed location rakhna chata ha
# warehouse = ("karachi","gulshan-iqbal","pakistan")
# city = warehouse([0])
# Area = warehouse([1])
# country = warehouse([2])
# print(city)
# print(Area)
# print(country)
# Dictionary mein data key value pairs ki form mein store hota hai
# product = {
# "name" :  "smart watch",
# "price" : 3000,
# "category" : "electronis",
# "stock" : 20
# }
# print(product)
# set ek collection hota hai jou duplicate value ko automatically remove karta ha 
# catogories = {
#       "Electronic",
#       "clothing" ,
#       "shoes" ,
#       "Electronic"
# }
# print(catogories)

# categories = {"Electronics", "Clothing"}

# categories.add("Shoes")

# categories.remove("Clothing")

# print(categories)

# Mini Project

 # Tuple: fixed store location
store = ("Karachi", "Pakistan")

# List containing dictionaries
products = [
    {
        "name": "Smart Watch",
        "price": 2500,
        "stock": 10,
        "category": "Electronics"
    },
    {
        "name": "Headphones",
        "price": 1800,
        "stock": 5,
        "category": "Electronics"
    },
    {
        "name": "T-Shirt",
        "price": 1200,
        "stock": 15,
        "category": "Clothing"
    }
]

# Set: unique categories
categories = set()

for product in products:
    categories.add(product["category"])

print("Store:", store)
print("Available Categories:", categories)

print("\nAvailable Products:")

for product in products:
    print("----------------")
    print("Name:", product["name"])
    print("Price:", product["price"])
    print("Stock:", product["stock"])
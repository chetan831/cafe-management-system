#define the menu of the restuarant
menu = {
  'pizza' : 40,
  'pasta' : 50,
  'burger' : 60,
  'coffee':100,
  'icecream': 120,
}

#Greet
print("welcome to PYTHON Restaurant")
print("pizza :40\npasta : 50\nburger : 60\ncoffee:100\nicecream: 120")

order_total = 0

item_1 = input("enter the name of  item you want to order=")
if item_1 in menu :
  order_total += menu[item_1]
  print(f"your item {item_1} has been added to your order")
else :
  print(f" ordered item{item_1} is not available")
  
another_order = input("do you want add another item? (yes/No)")
if another_order == "yes":
  item_2= input("enter youer second item")
  if item_2 in menu :
    order_total += menu[item_2]
    print(f"your item {item_2} has been added your order")
  else :
    print(f"order item {item_2} is not available")

print(f"the total amount of item to pay is {order_total}")
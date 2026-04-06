# age = int(input("Enter your age: "))
# # print(f"Your age is {age}")

# if (age > 18):
#   print("You can drive")
# else:
#   print("You cannot drive")

applePrice = 195
budget = 200

if ((budget - applePrice) > 30):
  # print("Buy it")
  pass
elif ((budget - applePrice) < 10):
  # print("I should rethink to buy it")
  pass
else:
  # print("I shouldn't buy it.")
  pass

# number = int(input("Enter a number: "))

# if (number < 0):
#   print("It is negative")

# elif (number > 0):
#   if (number <= 10):
#     print("Number is between 1 to 10")
#   elif (number > 10 and number <= 20):
#     print("Number is between 11 to 20")
#   elif (number > 20):
#     print("Number is above 20")
  
# else:
#   print("Number is zero")

x = int(input("enter the value of x: "))

match x:
  case 0:
    print('x is zero')
  case _ if x%2 == 0:
    print('x is even')
  case _ if x % 2 != 0:
    print('x is odd')
  case _ if x < 10:
    print('x is less than 10')
  case _:
    print(x)

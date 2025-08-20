Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> print("Welcome to Python Pizza Deliveries!")
... size = input("What size pizza do you want? S, M or L: ")
... pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
... extra_cheese = input("Do you want extra cheese? Y or N: ")
... 
... bill=0
... if size == "S":
...     bill += 15
... elif size =="M":
...     bill += 20
... elif size == "L":
...     bill =+ 25
... else:
...     print("You typed the wrong inputs.")
... if pepperoni == "Y":
...     if size == "S":
...         bill += 2
...     else:
...         bill += 3
... 
... 
... if extra_cheese == "Y":
...     bill += 1
... 

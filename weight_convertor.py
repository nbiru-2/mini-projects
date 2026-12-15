import math
weight=float(input("Enter your weight: "))
current=input("Kilograms or Pounds(K or P)?")
while current not in["K","k","P","p"]:
    current=input("Invalid measure.Kilograms or Pounds(K or P).Try again: ")
if(current=="k"or current=="K"):
    result=weight * 2.20462
    print(f"{weight} kg is {math.floor(result)} pounds ")

if(current=="p"or current=="P"):
    result=weight / 2.20462
    print(f"{weight} pounds is {math.floor(result)} kgs ")


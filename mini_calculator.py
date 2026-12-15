# user selects and operator the perfoms actions
#enters two numbers 

operator=input("Enter operator (+,-,*,/): ")
while operator not in ["+", "-", "*", "/"]:
    operator=input("Invalid operator.Enter again(+,-,*,/): ")
first_number=float(input("Enter first number: "))
second_number=float(input("Enter second number: "))
not_zero=True
if(operator=="+"):
    result=first_number+second_number
    print(f"The result is {result}")

elif(operator=="-"):
    result=first_number-second_number
    print(f"The result is {result}")

elif(operator=="*"):
    result=first_number*second_number
    print(f"The result is {result}")

elif(operator=="/"):
    while second_number==0:
       #not_zero=False
       second_number=float(input("Denominator can not be zero enter second number again: "))

    #if(not_zero):
    result=first_number/second_number
    print(f"The result is {result}")

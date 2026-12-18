# python compound interest calculator

#a=p(1+r/n)ˆt
#a is final amount p is intial principal balance r is iterest rate t is number of time 

print("Welcome user let's calculate your compund interested")

while True:
    p=float(input("Please enter your initial principal balance : "))
    if p<0:
        print("Invalid enter a positive number")
    else:
        break;
while True:
    r=float(input("Please enter the interest rate : "))
    if r<0:
        print("Invalid enter a positive number")
    else:
        r/=100
        break;

while True:
    t=int(input("Please enter the number of time period in years : "))

    if t<0:
        print("Invalid enter a positive number")
    else:
        break;

a=p*pow((1+(r)),t)

print(f"Interest rate in {t} years is {a}")
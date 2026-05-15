amount = float(input("Enter amount of your money: "))
kind = str(input("Is this amount is Dollar or Azn?: "))
DollarToAzn = amount*1.7
AznToDollar = amount/1.7
if kind == "Dollar":
    print("Your money in AZN")
    print(DollarToAzn)
elif kind == "AZN":
    print("Your money in Dollar")
    print(AznToDollar)

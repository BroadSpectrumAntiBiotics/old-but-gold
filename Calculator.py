kind_of_calculator = int(input("1-sum, 2-sub, 3-multiplication, 4-divison: "))

if kind_of_calculator == 1:
  num1 = float(input("First number: "))
  num2 = float(input("Second Number: "))
  sum = num1 + num2
  print(sum)
elif kind_of_calculator == 2:
  num3 = float(input("First number: "))
  num4 = float(input("Second number: "))
  sum = num3 - num4
  print(sum)
elif kind_of_calculator == 3:
  num6 = float(input("First number: "))
  num7 = float(input("Second number: "))
  sum = num6 * num7
  print(sum)
elif kind_of_calculator == 4:
  num8 = float(input("First number: "))
  num9 = float(input("Second number: "))
  sum = num8 / num9
  print(sum)

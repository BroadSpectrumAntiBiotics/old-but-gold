import time

Minute = int(input("Enter minute(MAX-59): "))
Second = int(input("Enter second(MAX-59): "))

while Second >= 0:
    print("Minute is "+str(Minute)+" Second is " + str(Second))
    Second = Second - 1
    time.sleep(1)
    if Second == 0:
        if (Minute is int(0)) and (Second == int(0)):
            print("The End")
            break
        Minute = Minute - 1
        Second = 60
        Second = Second - 1
              
        

num = int(input("Enter an integer number: " ))
if(num%7 == 0) and (num%5 == 0):
    print("Divisible by both")
elif(num%7 == 0) and (num%5 != 0):
    print("Divisible by 7 only")
elif(num%5 == 0) and (num%7 != 0):
    print("Divisible by 5 only")
else:
    print("Divisible by none");

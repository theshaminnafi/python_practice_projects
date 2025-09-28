"""
a)  No tax if you get paid less than 10,000
b) 5% tax if you get paid between 10,000 and 20,000 (both inclusive)
c) 10% tax if you get paid more than 20,000
d) NO TAX IF YOU ARE LESS THAN 18 YEARS OLD.
Hint: Take payment and age as user as inputs; then calculate tax and print it. 

"""
age = int(input("Enter age"))
payment = int(input("Enter payment"))

if(age>=18):
    if(payment<10000):
        print("No tax")
    elif(payment>=10000) and (payment<=20000):
        print("5% Tax")
    elif(payment>20000):
        print("10% Tax")
else:
    print("No tax")
#functions
"""
str = "this  is loading ML"
print(str.endswith("ML")) #compare end characters
print(str.capitalize()) #capitalize the first char
print(str.replace("i", "s")) #replace alphabets
print(str.replace("ML","AI"))
print(str.find("d")) #returns index of first occurer
print(str.find("ML"))
print(str.count("i")) #count occurences
print(str)
"""

#conditions
#if-elif-else\
"""
age = 21
if(age >= 18):
    print("Can drive") #indentation
elif(age<18):
    print("study")
else:
    print("invalid")


grade = int(input("Enter grade: "))

if(grade>=90):
    print("A")
elif(grade>=80 and grade<90):
    print("B")
else:
    print("C")
    """

num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))
num3 = int(input("Enter num1: "))
print("Greater number is: ")
if(num1>num2 and num1>num3):
    print(num1)
elif(num2>num1 and num2>num3):
    print(num2)
else:
    print(num3)
    

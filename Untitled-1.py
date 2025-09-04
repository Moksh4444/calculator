def add(a,b):
    print(a+b)
def sub(a,b):
    print(a-b)
def mul(a,b):
    print(a*b)
def div(a,b):
    print(a/b)
def pow(a,b):
    print(a**b)
def calculator():
    print("select operation")
print("1.add")
print("2.sub")   
print("3.mul")   
print("4.div")   
print("5.pow")   
choice=input("enter choice(1/2/3/4/5):")
num1 = float(input("enter the first number:"))
num2 = float(input("enter the second number:"))
if choice=="1":
    print("result:",add(num1,num2))
elif choice=="2":
    print("result:",sub(num1,num2))
elif choice=="3":
    print("result:",mul(num1,num2))
elif choice=="4":
    print("result:",div(num1,num2))
elif choice=="5":
    print("result:",pow(num1,num2))
else:
    print("invalid choice")
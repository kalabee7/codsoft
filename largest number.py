a=int(input("enter the number:"))
b=int(input("enter the number:"))
c=int(input("enter the number:"))
if(a>b or b>a):
    print("largest number is",a)
else:
    print("largest number is",b)
if (a>c or c>a):
    print("largest number is",a)
else:
    print("largest number is",c)
if(b>c or c>b):
    print("largest number is",b)
else:
    print("largest number is",c)

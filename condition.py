# marks = int(input("enter marks: "))
# if(marks >= 90):
#     print("a grade")
# elif(marks >= 80 and marks < 90):
#     print("b grade")
# elif(marks >=70 and marks < 80):
#     print("c grade")
# elif(marks >=60 and marks < 70 ):
#     print("d grade")
# else:
#     print("fail")

a = int(input("enter a number a "))
b = int(input("enter a number b "))
c = int(input("enter a number c "))
d = int(input("enter a number d "))
if(a > b):
    if(a>c and a>b and a>d):
        print("a is greatest")
elif(b>c and b>d ):
    
    print("b is greatest")
elif(c>d ):
    print("c is greatest")
else:
    print("d is greatest")
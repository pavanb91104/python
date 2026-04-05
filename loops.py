# while loop
# q1
i=0
while i<=100:
    print(i)
    i+=1

# q2
i=100
while i>=0:
    print(i)
    i-=1

# # q3
n = int(input("enter a number"))
i=0
while i<=10:
    print(n*i)
    i+=1

# q4
list = [1,4,9,16,25,36,49,64,81,100]
x = int(input("enter a number"))
i = 0
while i<len(list):
    if(list[i] == x):
        print("present in list at index",i)   
    
    i+=1

# # break and continue
i=0
while i<=10:
    print(i)
    if i==7:
        break
    i+=1

i=0
while i<=10:
   
    if i==7:
       i+=1
       continue
    print(i)
    i+=1

# # for loop
num = ("pavanb")
for val in num:
    print(val)

# # for with else
num = ("pavanb")
for val in num:
    print(val)
else:
    print("pavanb")

# q1
x = int(input("enter a number"))
list = [1,4,9,16,25,36,49,64,81,100]
for val in list:
    if val == x:
     print(val, "present in the list at index ",list.index(val))

# q2
n = int(input("enter number"))
sum = 1
for i in range(1,n+1):
    sum*=i
print(sum)

# # using while loop to print sum of n natural no

n = int(input("enter no"))
sum = 0
i=0
while i<=n:
    sum+=i 
    i+=1
print(sum)











# # range()
# n = int(input("enter a number"))
# for i in range(1,11):

#     print(n*i)

# #pass statement
# for u in range(10):
#     pass
# print("pavan")

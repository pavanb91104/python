# def cal_sum(a,b):
#     sum=a+b 
#     return sum
# ##average of three number
# def avg(a,b,c):
#    s=(a+b+c)/3
#    return s


# for n in range(2):
#     for j in range(2):
#      j=cal_sum(n,j) + avg(11,12,99)
#      print(j)

##function to print length

# jay = ["banglore","mysore","mumbai"]

# def print_list(list):
#    print(len(list))
# print_list(jay)

# ##usd to inr function
# def usdtoinr(n):
#     usdinr = 83
#     inr = usdinr*n
#     return inr
    
# i = int(input("enter the usd"))
# print( i,"usd in inr is ",usdtoinr(i))


#  ##recursion -loops and recursion do's same work we use it according to the time complexity
 

##factorial pgm
# def fact(n):
#     if(n == 0 or n == 1):
#         return 1
#     else:
#      return n * fact(n-1)
    
# j = fact(5)
# print(j)

## fibonacci
# def fib(n):
#     if(n == 0):
#         return 0
#     elif(n == 1):
#        return 1
#     else:
#      return fib(n-2) + fib(n-1)

# for i in range(1,10,-1): 
#  j = fib(i)
#  print(j)

## sum of first n in recursion

# def sumofn(n):
#     if(n == 0):
#      return 0
#     else:
#        return sumofn(n-1)+n
    
# p=sumofn(100)
# print(p)


##recursive function to print all elements

def printall(list, idx=0):
    
    if(idx == len(list)):
      return 0 
    print(list[idx])
    printall(list,idx+1)



list = ["1","2","3","4","5","6","7","8","9","10","11"]
printall(list)

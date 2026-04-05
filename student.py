
n = int(input("enter the no of students data you wwanted to enter :"))
name = []
percentage = []

for i in range(1,n+1):
  
   nm = input(f"enter the name of student {i}: ")
   name.append(nm)
   per = int(input("enter the percentage "))
   percentage.append(per)

print(name)
print(percentage)

sort = sorted(percentage)

print("****************the person with highest percentage******************")
highest_marks = sort[-1]

for i in range(n):
   if( highest_marks == percentage[i]):
      print("highest marks is ",highest_marks,end=" ")
      print("scored by ",name[i])

print("****************grade for students******************")

for i in range(n):
   if percentage[i] >= 90 :
      print(name[i],"gotcha A grade")
   elif(percentage[i]< 90 and percentage[i]>=80):
      print(name[i],"gotcha B grade")
   elif(percentage[i]< 80 and percentage[i]>=70):
      print(name[i],"gotcha C grade")
   elif(percentage[i]< 70 and percentage[i]>=60):
      print(name[i],"gotcha D grade")
   elif(percentage[i]< 60 and percentage[i]>=50):
      print(name[i],"gotcha E grade")
   else:
      print(name[i],"gotcha F grade")

## ranking students
print("****************ranking students******************")
def fun(n):
   rank = 1
   for i in range(n):
     for j in range(n):
       if(percentage[j] == sort[-1]  ):
          if( percentage[j] >=50):
             print("rank",rank,"is backed by ",name[j],"with percentge",percentage[j])
             sort.remove(percentage[j])
             if(len(sort) == 0):
                break
                rank+=1
             else:
        
                print("rank",-1," because ",name[j],"with percentge",percentage[j],"is not eligible for ranking because they failed by scoring less than 50%")
                break
# ## different modes

# f = open("favmovies.txt","a+")
# f = open("favmovies.txt","r+")
# f = open("favmovies.txt","w+")
# f = open("favmovies.txt","r")
# f = open("favmovies.txt","w")
# f = open("favmovies.txt","a")
# f.write("abc")
# data = f.read()
# print(data)
# print(type(data))
# f.close()

# # using with keyword to open
with open("favmovies.txt","r") as f:
    data = f.readline(100)
    print(data)
    f.close()
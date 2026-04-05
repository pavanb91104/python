col = set()
col.add(1)
col.add(2)
col.add(3)
col.add(1)
print(col)

col.remove(1)
print(col)

col.pop()
print(col)

set1 = {1,2,3}
set2 = {3,4,5,1,7}
print(set1.union(set2))
print(set1.intersection(set2))

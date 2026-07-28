list=[1,1,2,4,3,4,5,6,5]
remove=[]

for i in list:
    if i not in remove:
        remove.append(i)
print(remove)

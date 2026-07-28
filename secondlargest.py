l=[1,6,4,3,2]
max=l[0]

for i in l:
    if i>max:
        smax=max
        max=i
    if max!=i and i>smax:
        smax=i
print(smax)


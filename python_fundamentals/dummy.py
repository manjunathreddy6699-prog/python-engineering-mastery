
l = [8,3,4,5,6,7,7,7]


f = 0
s = 0

for i in l:
    if i > s and i != f:
        s =i
    if s > f :
        f,s = s,f
    
    
print(f,s)
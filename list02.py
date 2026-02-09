dat = [20,30,10]

print(dat)

total=0
for i in range(len(dat)):
    total +=dat[i]
print('total=',total)

dat.sort()
print(dat)

wdat = dat.copy()
print(wdat)

dat.append('ABC')
print(dat)
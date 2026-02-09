#数が一致しない多重代入
#a , b = 10 , 20 , 30
#print('a:' , a)
#print('b:' , b)

#リスト(配列)の代入
a = [10 , 20 , 30]
print('a:' , a)
for i in range(len(a)):
    print(a[i])
a[1]=50
b = a 
b[1]=100
for x in a:
    print(x)
for i in range(len(b)):
    print(b[i])

#【*】を付加すると、そこからリスト扱い(Python3からの機能)
a , b , *c = [10 , 20 , 30 , 40 , 50]
print('a:' , a)
print('b:' , b)
print('c:' , c)

#タプルとして代入
d = (10 , 20 , 30)  #()無でも同じ扱いであるが通常は付加する 
print('d:' , d)
for i in range(len(d)):
    print(d[i])
d[1]=50 
for y in d:
    print(y)
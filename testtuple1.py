fruites = ( 'apple' , 'peach' , 'melon' , 'orange' , 'apple' , 'strawberries')
print('fruites:' , fruites)
for i in range(len(fruites)):
    print(fruites[i])
for x in fruites:
    print(x)

work = fruites[1:4]
print('work:' , work)

if( 'melon' in fruites ):
     print("〇")
else:
     pass #←何もしない文

#idx = fruites.index('apple')
idx = frites('grape')
print('idx:' , idx )

cnt = fruites.count('apple')
print('cnt:' , cnt)
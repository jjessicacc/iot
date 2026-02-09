fruits = {'Apple' , 'Banana' , 'Peach' , 10 , 'Apple'}
print(fruits)    #値の重複NG・何でも型がOK・常に格納順番はバラバラ

print(len(fruits))
for val in fruits:
    print(val)

fruits.add('Banana')  #存在する値を追加
print(fruits)
fruits.add('Melon')   #存在しない値を追加
print(fruits)

fruits.remove(10)         #値の削除
print(fruits)
#fruits.remove('Orenge')  #値の削除(無いとエラー)
#print(fruits)

rtn = 'Banana' in fruits  #値が存在するか？
print(rtn)
rtn = 'Orenge' in fruits
print(rtn)
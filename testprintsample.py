print('ABC')  #"ABC"でも可能
print('山田\n太郎')


str1 = 'ABC'
print(str1)
print('str1:' , str1)
print('str1:' + str1)
str2 = 'XYZ'
print(str1 , str2 , sep=',')


dat1 = 10
print('dat1:' , dat1)
print('dat1:' + str(dat1))  #str()が無いとエラー
dat2 = 20
print(dat1+dat2)

array=[10,20,30]
print('array:' , array)
for i in range(len(array)):
    print(array[i])
print(*array)

tuple=(40,'Apple',100 ,'Melon')
print(tuple)

money = 1200
print('金額は\%d円です' % (money))

pi = 3.141952
print(pi)
print('円周率:%.2f' % (pi))

name = '田中'
ave = 75.456
print('%sさんの平均点:%.1fです' % (name , ave))


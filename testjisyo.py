fruits = {'Apple':'りんご' , 'Banana':'バナナ' , 'Peach':'もも' }
print(fruits)        #辞書一覧表示
print(len(fruits))   #登録辞書数の表示

print(fruits['Banana'])  #キーとなる値は？
#print(fruits['バナナ']) #逆はNG(存在しない)
#print(fruits['Melon'])　#存在しないのでエラー

fruits['Melon'] = 'メロン' #キーと値の追加
print(fruits)

fruits['Apple'] = 'リンゴ' #値の変更
print(fruits)

print('Banana' in fruits)  #キーが存在するか？
print('Orenge' in fruits)

rtn = fruits.get('Banana',-1)      #キーが一致したら値を返す
print('rtn:' , rtn)
rtn = fruits.get('Strawberry',-1)  #キーが不一致なら-1を返す
print('rtn:' , rtn)

fruits.setdefault('Banana','バナナ') #キーが存在しない場合、キーと値を登録
print(fruits)
fruits.setdefault('Strawberry','いちご')
print(fruits)

print(fruits.keys())    #キーのみ取得
print(fruits.values())  #値のみ取得
print(fruits.items())   #キーと値を取得

for en , jp  in fruits.items(): #イテレートで表示
    print(en + ':' + jp) 

del fruits['Peach']   #キーと値の削除
print(fruits)

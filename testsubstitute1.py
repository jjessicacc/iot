#単純な代入
a = 10
print('a:',a)


#多重代入１
a = b = c = 0
print('a:', a)
print('b:', b)
print('c:' ,c)

#多重代入２
a , b , c = 10 , 20 , 'moji'
print('a:' , a)
print('b:' , b)
print('c:' , c)

#セイウチ演算子 (Python3.8 からの機能）
#バージョン確認 【 python V 】 をコマンドプロンプトで入力する
print(str := 'ABC')
print('str:' , str)

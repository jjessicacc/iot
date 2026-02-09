class  Gakusei:

      def  __init__(self , no , name , score):
              self.no = no
              self.name = name
              self.score = score

      def  hyoka(self):
              if(self.score >= 60):
                    print("合格")
              else:
                    print("不合格")


#インスタンスの生成(クラスの生成)
aoki = Gakusei('JN0001' , '青木' , 70) 

#メソッド呼び出し
print(aoki.name , "さんの評価")
aoki.hyoka()

#直接値を変更することもできる
aoki.name='鈴木'
aoki.score=50

print(aoki.name , "さんの評価")
aoki.hyoka()

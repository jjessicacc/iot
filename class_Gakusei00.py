class  Gakusei:

      def  __init__(self , no , name='名無し' , score=0):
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
nana = Gakusei('JN0002')

#メソッド呼び出し
print(aoki.name , "さんの評価")
aoki.hyoka()
print(nana.name , "さんの評価")
nana.hyoka()


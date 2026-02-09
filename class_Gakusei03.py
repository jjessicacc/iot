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


#サブクラス(国語)
class Kokugo(Gakusei):     
     
      #def __init__(self , no , name , score):
      #        super().__init__(no , name , score)

      #オーバーライド
      def  hyoka(self):
              print("《国語の評価》")
              if(self.score >= 50):
                    print("合格")
              else:
                    print("不合格")

#インスタンスの生成(クラスの生成)
aoki = Kokugo('JN0001' , '青木' , 55) 

print(aoki.name , "さんの評価")
aoki.hyoka()


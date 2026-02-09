class  Gakusei:
      #クラス変数
      base = 60

      def  __init__(self , no , name , score):
              self.no = no
              self.name = name
              self.score = score

      def  hyoka(self):
              if(self.score >= Gakusei.base):
                    print("合格")
              else:
                    print("不合格")


#インスタンスの生成(クラスの生成)
aoki = Gakusei('JN0001' , '青木' , 70) 
suzu = Gakusei('JN0002' , '鈴木' , 50) 
yama = Gakusei('JN0003' , '山本' , 90) 

#配列の初期化と操作
gaku = [aoki , suzu , yama]
for g in gaku:
    print(g.name , "さんの評価")
    g.hyoka()



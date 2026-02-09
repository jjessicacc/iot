class  Gakusei:

      def  __init__(self , no , name , score):
              self._no = no
              self._name = name
              self._score = score

      def  hyoka(self):
              if(self._score >= 60):
                    print("合格")
              else:
                    print("不合格")

      def  get_no(self):
              return self._no

      def  set_no(self , no):
              if isinstance(no , str) and no != '':
                   self._no = no 

      def  get_name(self):
              return self._name

      def  set_name(self , name):
              if isinstance(name , str) and name != '':
                   self._name = name 

      def  get_score(self):
              return self._score

      def  set_score(self , score):
              if isinstance(score , int):
                   self._score = score 

#インスタンスの生成(クラスの生成)
aoki = Gakusei('JN0001' , '青木' , 70) 

#print(aoki.name , "さんの評価")
print(aoki.get_name() , "さんの評価")
#メソッド呼び出し
aoki.hyoka()

#aoki.set_no(10);
aoki._no=20;

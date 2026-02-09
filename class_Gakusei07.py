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

      @property
      def  no(self):
              return self._no

      @no.setter
      def  no(self , no):
              if isinstance(no , str) and no != '':
                   self._no = no 
      @property
      def  name(self):
              return self._name

      @name.setter
      def  name(self , name):
              if isinstance(name , str) and name != '':
                   self._name = name

      @property
      def  score(self):
              return self._score

      @score.setter
      def  score(self , score):
              if isinstance(score , int):
                   self._score = score 



#インスタンスの生成(クラスの生成)
aoki = Gakusei('JN0001' , '青木' , 70) 

print("番号:" , aoki.no , ":" , aoki.name , "さんの評価")

#メソッド呼び出し
aoki.hyoka()

aoki.score = 40

print("番号:" , aoki.no , ":" , aoki.name , "さんの評価")

aoki.hyoka()


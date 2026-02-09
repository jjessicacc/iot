class  Gakusei:

      def  __init__(self , no , name , score):
              self.no = no
              self._no = no
              self.__no = no
              self._name = name
              self._score = score              

      def  get_no(self):
              return self.__no
  
#インスタンスの生成(クラスの生成)
aoki = Gakusei('JN0001' , '青木' , 70) 

print(aoki.no)
aoki.no ='JN0002'
print(aoki.no)

print(aoki._no)
aoki._no='JN0003'
print(aoki._no)

print(aoki.get_no())
print(aoki.__no)
aoki.__no='JN0004'
print(aoki.__no)

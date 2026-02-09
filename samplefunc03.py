def  add(x , y):
     print(__name__)
     ans = x + y
     return ans

#*********************************

if __name__ == "__main__":

     print(__name__)
     
     a = int(input('samplefunc03:値入力1-->'))
     b = int(input('samplefunc03:値入力2-->'))

     kotae = add(a , b)
     print('samplefunc03答え:' , kotae)

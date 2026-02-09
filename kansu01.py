#関数の定義:add()
def add(a,b):
   ans = a + b
   return ans

#関数の定義:sub()
def sub(a,b):
   ans = a - b
   print('減算:',ans)

dat1 = int(input('数値1-->'))
dat2 = int(input('数値2-->'))

rtn = add(dat1, dat2)
print('加算:', rtn)

sub(dat1,dat2)
#戻り値が１つの場合
def keisan1(aa , bb):
    ans = aa + bb
    return ans

#戻り値が２つの場合
def keisan2(aa , bb):
    ans1 = aa + bb
    ans2 = aa - bb
    return ans1 , ans2     

a = 20
b = 10

kotae = keisan1(a , b)
print('kotae:' , kotae)

kotae1 , kotae2 = keisan2(a , b)
print('kotae1:' , kotae1)
print('kotae2:' , kotae2)
 
set1 = {1,2,3,4,5,6}
set2 = {5,6,7,8,9,10}

print(set1 | set2)  #和集合【set1.union(set2)】でも同じ
print(set1 & set2)  #積集合【set1.intersection(set2)】でも同じ
print(set1 - set2)  #差集合【set1.defference(set2)】でも同じ
print(set2 - set1)
print(set1 ^ set2)  #排他的論理和【set1.syymmetric_difference(set2)】でも同じ



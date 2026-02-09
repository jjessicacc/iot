name = ['AOKI','SUZUKI','YAMAMOTO']

print(name[0])
print(name[1])
print(name[2])

print(name)

for i in range(len(name)):
  print(name[i])

name.append('NAKAI')
print(name)

name.insert(2,'SATO')
print(name)

name[0]='DESAKI'
print(name)

name.remove('YAMAMOTO')
print(name)

del name[1]
print(name)

name.clear()
print(name)
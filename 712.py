name_dic={}
ID_dic={}
t=0
while True:
    n=input()
    if n=='END':
        break
    else:
        ID,name=n.split()
        name_dic[name]=name_dic.get(name,0)+1#NAME:TIMS
        ID_dic[ID]=ID_dic.get(ID,name)#ID:NAME
        t+=1
for i in range(t):
    print(name_dic[(ID_dic[i])])

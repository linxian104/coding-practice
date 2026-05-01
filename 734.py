name_dic={}
ID_dic={}

while True:
    n=input()
    if n=='END':
        break

    else:
        ID,name=n.split()
        name_dic[name]=name_dic.get(name,0)+1#NAME:TIMS
        ID_dic[ID]=name#ID:NAME
    
for ID in sorted(ID_dic):
    ans=ID_dic[ID]
    print(name_dic[ans])
ac={}
while True:
    n=input()
    if n=='END':
        break
    user,numb,res=n.split()
    if user not in ac:
        ac[user]=0
    if res=='AC':
        if numb not in ac[user]:
            ac[user]+=numb
print(ac)


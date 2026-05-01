n=int(input())
dic={}

for _ in range (n):
    inputs = input().split()
    x= int(inputs[0])
    if x==1:
        name=inputs[1]
        dic[name]=dic.get(name,0)+1


    elif x==2:
        name=inputs[1]
        dic[name]-=1
        if dic[name]==0:
            dic.pop(name)

    elif x==3:
        for name in sorted(dic):
            print(name,dic[name])

    elif x==4:
        print(len(dic))





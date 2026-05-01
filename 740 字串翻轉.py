n=int(input())
for i in range(n):
    x=input().lower()
    c=[]
    for j in x:
        if  j.isalpha()==True or j.isdigit()==True:
            c.append(j)
    #print(c)
    s=''.join(c)
    #print(s[::-1])
    if s==s[::-1]:
        print('Za Warudo!!')
    else:
        print('ROADO ROLLA DA!!')
    
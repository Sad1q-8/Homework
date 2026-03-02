##Task 1
##def cem() :
##    s=0
##    while True :
##        x=int(input())
##        if x!=-1 :
##            s+=x
##        else :
##            return s
##if cem() % 2 == 0 :
##    print("cut")
##else :
##    print("tek")
##Task 2
##def f(a,b):
##    if (a/b)%2==0:
##        return True
##    else: return False
##a=int(input())
##b=int(input())
##print(f(a,b))
##Task 3
##def f(n,k):
##    if k**2==n:
##        return True
##    else: return False
##a=int(input())
##b=int(input())
##print(f(a,b))
##Task 4
##def pronic (x) :
##    c= int(x**(1/2))
##    if x == c*(c+1) :
##        return True
##    return False
##a=int(input())
##b=int(input())
##for i in range (a,b+1) :
##    if pronic(i) :
##        print(i)
##Task 5
##def uzunluq(a) :
##    s=0
##    while a:
##        s += 1
##        a //= 10
##    return s
##print(uzunluq(abs(int(input()))))
##Task 6
##def uzunluq(a) :
##    s=0
##    while a:
##        s += 1
##        a //= 10
##    return s
##def dis(a) :
##    k = 0
##    c = a
##    while a :
##        k += (a % 10)**(uzunluq(a))
##        a //= 10
##    if k == c :
##        return True
##    return False
##a= int(input())
##b= int(input())
##for i in range (a,b+1) :
##    if dis(i) :
##        print(i)
##Task 7
##def cur(n):
##    if (2**n+1) % (2*n+1) == 0:
##        return True
##    return False
##a= int(input())
##b= int(input())
##for i in range (a,b+1) :
##    if cur(i) :
##        print(i)
##Task 8
##def kemp(x) :
##    s = 0
##    c = 1
##    for i in range (1,x+1) :
##        c *= i
##        s += 1
##        if c % x == 0 :
##            return s
##a= int(input())
##b= int(input())
##for k in range (a,b+1) :
##    print(f"{k}->{kemp(k)}")
##Task 9
##def sade(a):
##    if a == 1 :
##        return False
##    elif a == 2 :
##        return True
##    for i in range(2,a):
##        if a % i ==0:
##            return False
##    return True
##def cem(y) :
##    s=0
##    while y:
##        s += y%10
##        y //= 10
##    return s
##def moran(x) :
##    if x % cem(x)!=0:
##        return False
##    l= x // cem(x)
##    if sade(l):
##        return True
##    return False
##c= int(input())
##d= int(input())
##for k in range (c,d+1) :
##    if moran(k):
##        print(f"{k}-> Moran")
##    else: print(f"{k}-> non-Moran")
##Task 10
##def uzunluq(a) :
##    s=0
##    while a:
##        s += 1
##        a //= 10
##    return s
##def yoxlama(eded):
##    k=((eded//10**(uzunluq(eded)-1))+eded%10)**(1/2)
##    if k>3:
##        return True
##    return False
##f=int(input('Sayini daxil edin: '))
##for i in range(f):
##    m=int(input('Ededi daxil edin: '))
##    if yoxlama(m):
##        print(True)
##    else: print(False)
##Task 11
##def ebob(a,b):
##    while a != b :
##        if a > b :
##            a -= b
##        else:
##            b -= a
##    return a
##a,b=map(int,input('Ededleri daxil edin: ').split())
##if ebob(a,b) == 1 :
##    print(f'{a} ve {b} qarsiliqli sade ededlerdir')
##else:
##    print(f'{a} ve {b} qarsiliqli sade ededler deyil')
##Task 12
##def sade(a):
##    for i in range(2,int(a**(1/2))+1):
##        if a % i == 0:
##            return False
##    return True
##def hibsade(x):
##    while x:
##        if sade(x) ==False:
##            return False
##        x //= 10
##    return True
##c= int(input())
##d= int(input())
##for k in range (c,d+1) :
##    if hibsade(k):
##        print(f"{k} ededi hiber sadedir")
##    else: print(f"{k} ededi hiber sade deyil")
##Task 13
##def ebob(a,b):
##    while a != b :
##        if a > b :
##            a -= b
##        else:
##            b -= a
##    return a
##def ekob(a,b):
##    return int(a*b/ebob(a,b))
##a,b=map(int,input('Iki natural eded daxil edin: ').split())
##print(f'EBOB({a},{b})={ebob(a,b)}\nEKOB({a},{b})={ekob(a,b)}')

        

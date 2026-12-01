from fractions import Fraction as F
from itertools import combinations
from random import Random

def check(n,E,word,d):
    c=2*d-1
    x=[F(1)]*n
    active=set()
    old={}
    for i in word:
        assert i not in active
        a=x[i]
        assert a>0 and (i not in old or a>=c*old[i])
        old[i]=a
        nxt=x[:]
        nxt[i]=-a
        for j in range(n):
            if (i,j) in E: nxt[j]+=2*d*a
        active={i}|{j for j in active if (i,j) not in E}
        assert {j for j in range(n) if nxt[j]<0}==active
        assert all(abs(nxt[j])>=abs(x[j]) for j in range(n))
        assert all(nxt[i]>=abs(nxt[j]) for j in active for i in range(n) if (i,j) in E)
        x=nxt
    if word: assert max(map(abs,x))>=c**((len(word)+n-1)//n-1)
    return len(word)

def words(n,E,P=(),A=frozenset()):
    yield P
    if len(P)==6: return
    for i in range(n):
        if i not in A:
            yield from words(n,E,P+(i,),{i}|{j for j in A if (i,j) not in E})

cases=steps=0
for n in range(1,5):
    pairs=list(combinations(range(n),2))
    for mask in range(1<<len(pairs)):
        E={(a,b) for j,(u,v) in enumerate(pairs) if mask>>j&1 for a,b in [(u,v),(v,u)]}
        for w in words(n,E):
            steps+=check(n,E,w,F(101,100))
            cases+=1
r=Random(4841)
for _ in range(400):
    n=r.randrange(4,13)
    E={(a,b) for u,v in combinations(range(n),2) if r.randrange(2) for a,b in [(u,v),(v,u)]}
    A=set()
    w=[]
    for _ in range(75):
        Q=sorted(set(range(n))-A)
        if not Q: break
        i=r.choice(Q)
        A={i}|{j for j in A if (i,j) not in E}
        w.append(i)
    steps+=check(n,E,w,r.choice([F(1001,1000),F(5,4),F(2),F(17,5)]))
    cases+=1
print(f"{cases:,} exact word tests; {steps:,} firing steps")

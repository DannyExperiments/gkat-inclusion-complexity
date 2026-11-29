from collections import deque
def seq(*xs): return ('seq', xs)
def test(v): return ('test',v)
def iff(a,b): return ('if',a,b)
def loop(a): return ('loop',a)
p=('p',)
ok=seq()
bad=('bad',)
def make(n,s,t,edges):
    k=max(1,(n-1).bit_length())
    edges=edges | {(t,t)}
    skip=seq(*(p,)*(k+1))
    drain=seq(loop(skip),p)
    def read(f):
        def rec(depth,v):
            if not depth: return f(v)
            return iff(seq(p,rec(depth-1,2*v+1)),seq(p,rec(depth-1,2*v)))
        return seq(p,rec(k,0))
    def pair(start=False):
        return read(lambda u: iff(read(lambda v:
            (iff(ok,ok if v==t else bad) if (u,v) in edges and (not start or u==s) else bad)),bad))
    e=seq(test(1),pair(True),loop(pair()),p,test(0))
    f=seq(skip,loop(read(lambda u: iff(read(lambda v: ok if (u,v) in edges else drain),ok))))
    return e,f

def compile_term(t):
    code=[('accept',),('reject',)]
    def emit(v): code.append(v); return len(code)-1
    def c(x,nxt):
        kind,*args=x
        if kind=='p': return emit(('step',nxt))
        if kind=='bad': return 1
        if kind=='test': return emit(('branch', nxt,1) if args[0] else ('branch',1,nxt))
        if kind=='if': return emit(('branch',c(args[0],nxt),c(args[1],nxt)))
        if kind=='loop':
            head=emit(None); body=c(args[0],head)
            code[head]=('branch',body,nxt)
            return head
        for y in reversed(args[0]): nxt=c(y,nxt)
        return nxt
    head=c(t,0)
    def step(i,bit):
        visited=set()
        while code[i][0]=='branch':
            if i in visited: return 'reject',1
            visited.add(i)
            i=code[i][1 if bit else 2]
        return code[i][0], code[i][-1] if code[i][0]=='step' else 1
    return head,step

def nonincluded(e,f):
    x,dx=compile_term(e); y,dy=compile_term(f)
    q=deque([(x,y)]); seen={(x,y)}
    while q:
        u,v=q.popleft()
        for b in [0,1]:
            a,i=dx(u,b); c,j=dy(v,b)
            if a=='accept' and c!='accept': return True
            if a=='step' and (i,j) not in seen:
                seen.add((i,j)); q.append((i,j))
    return False
def reachable(edges,s,t):
    seen={s}
    while True:
        if t in seen: return True
        z=seen|{v for u,v in edges if u in seen}
        if z==seen: return False
        seen=z
count=0
for n in (1,2,3):
    ee=[(u,v) for u in range(n) for v in range(n)]
    for mask in range(1<<len(ee)):
        edges={e for j,e in enumerate(ee) if mask>>j&1}
        for s in range(n):
            for t in range(n):
                assert nonincluded(*make(n,s,t,edges)) == reachable(edges,s,t)
                count+=1
print('All',count,'graph/start/target cases passed exact product reachability.')

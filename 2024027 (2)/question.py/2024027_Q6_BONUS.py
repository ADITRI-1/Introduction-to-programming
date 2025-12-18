def f(x,a=1,b=-10.5,c=34.5,d=-35):
    return a*x**3 + b*x**2 + c*x +d
    
def df(x):
    return 3*x**2 - 21*x + 34.5
    
def root(x0, max=1000,t_hold=0.2):
    for i in range(max):
        if df(x0) == 0:
            print("Derivative is zero. No solution found.")
            return None
        if abs(f(x0)) <= t_hold:
            return x0
        x0 = x0 - f(x0) / df(x0)
    return None

def all_roots_btw(x1,x2,step=0.1):
    roots=[]
    x0=x1
    while x0<=x2:
        rt=root(x0)
        if rt is not None and all(abs(rt - r) > 0.2 for r in roots):
            roots.append(rt)
        x0 += step
    return roots


print("Polynomial has roots in the range [0,10]")

opt= input("choose single root(s) or all roots in range(a)? ").strip().lower()
if opt =='s':
    x0 = float(input("Enter initial guess for the root (x0): "))
    maxi=int(input("Enter the number of iteration you want to go for"))
    req = root(x0, maxi,0.2)
    if req is not None:
        print(f"A root is around: {req}")
    else:
        print("No root within the maximum iterations.")
        
elif opt == 'a':
    x1 = float(input("lower bound (x1): "))
    x2 = float(input("upper bound (x2): "))
    allRoots = all_roots_btw(x1, x2)
    print(f"Roots found in the range [{x1}, {x2}]: {allRoots}")
def test():
    assert f(0)==-35
    assert df(0)==34.5
    assert f(1)==-10
test()
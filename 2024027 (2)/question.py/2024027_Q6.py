x0 = float(input("Enter initial guess for the root (x0): "))
def f(x):
    return x**3 - 10.5*x**2 + 34.5*x - 35
def df(x):
    return 3*x**2 - 21*x + 34.5
def root(x0, max):
    for i in range(max):
        if df(x0) == 0:
            return None
        if abs(f(x0)) < 0.2:
            return x0
        x1 = x0 - f(x0) / df(x0)
        x0 = x1 
    return None
req = root(x0, 10)
if req is not None:
    print(f"A root is around: {req}")
else:
    print("No root within the maximum iterations.")

def test():
    assert f(0)==-35
    assert df(0)==34.5
    assert f(1)==-10
test()
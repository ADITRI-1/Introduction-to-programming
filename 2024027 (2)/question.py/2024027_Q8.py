#question8 (by eulers method)
def differential_equation(a,h=0.1):
    s=int(a/h)
    x=0
    y=1
    for i in range(s):
        y=y+h*(x+y)
        x=x+h
    return y 
x=float(input("value of x is "))
result=differential_equation(x)
print(f"Required value of y={result:.4f} ")
print (differential_equation(3))
def test():
    assert differential_equation(5)==228.78170575939066
    assert differential_equation(3)==30.898804537772822
test()
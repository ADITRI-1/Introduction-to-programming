def demand(a, b, p):
    return (2.71**(a - b * p))
def supply(c, d, p):
    return (2.71**(c + d * p))
a = 10
b = 1.05
c = 1
d = 1.06
p=1
demand_val=demand(a,b,p)
supply_val=supply(c,d,p)
while demand_val>supply_val:
    p=p*1.05
    demand_val=demand(a,b,p)
    supply_val=supply(c,d,p)
print("price at equilibrium:",p)
print("supply:",supply(c,d,p)) 
print("demand:",demand(a,b,p))
def test():
    assert demand(10,1.05,1)==7500.239874502174
    assert supply(1,1.06,1)==7.796806196662165
test()
    
def gcd(i, j):
    if(j == 0):
        return abs(i)
    else:
        return gcd(j, i % j)
    
def count(N):
    count=0
    for i in range(1,N+1):
        for j in range(1,N+1):
            if gcd(i,j)==1:
                count+=1
    return count 
def density(N):
    d=N*N
    den=(count(N))/d
    return den
def req(r=0.2):
    theoretical=6/((3.14)**2)
    N=1
    while True:
        dens=density(N)
        if abs(dens-theoretical)/theoretical<=r:
            return N,dens
        N+=1   
N,dens=req()
print(f"The value of N for which the density comes within 20% of theortical i.e 6/pi**2 is: {N}")
print(f"Actual density at N={N}: {dens}")

def test():
    assert count(3)==7
    assert count(5)==19
    assert count(2)==3
    assert density(2)==0.75
    assert density(5)==0.76
    assert density(1)==1
    
test()
  
    


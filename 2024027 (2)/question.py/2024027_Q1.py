#question_1
#determining the distance 
import math
a=float(input()) #start_time
b=float(input()) #end_time
def vel(t):
    
    v=2000*math.log(140000/(140000-2100*t))-9.8*t
    return v
    
def distance(a,b):
    d=0
    t=a
    while t<b:
        u=vel(t)
        u1=vel(t+0.25)
        avg=(u+u1)/2
        d+=avg*(0.25)
        t+=0.25
    return d
def _test():
    assert distance(0,10)==1091.21556373556840
    assert distance(10,30)==10657.532221394382
_test()

print(distance(a,b))

        




    
       
    
    
    
    

#question 2
degrees=float(input())
base=float(input()) #in meters
radian = (3.14/180)*degrees
def fact(x):
    if x==1 or x==0:
        return 1
    else:
        return x*fact(x-1)
    
def cos(radian):
    value=0
    for i in range(10):
        y=(((-1)**(i))*(radian**(2*i)))/fact(2*i)
        value+=y
    return value
def sin(radian):
    value=0 
    for i in range(10):
        y=((-1)**(i))*(radian**(2*i + 1))/fact(2*i + 1)
        value+=y
    return value
def _test():
    assert fact(2)==2
    assert round(cos(0), 2) == 1.00
    assert round(sin(0), 2) == 0.00
_test()   
line_from_person_to_top_of_pole= base/cos(radian)
the_height_of_pole = (sin(radian)/cos(radian))*base
print(f"{line_from_person_to_top_of_pole}")
print(f"{the_height_of_pole}")
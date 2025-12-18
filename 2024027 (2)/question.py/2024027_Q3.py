n = int(input())
def one(u):
    if u == 0: return ""
    elif u == 1: return "one"
    elif u == 2: return "two"
    elif u == 3: return "three"
    elif u == 4: return "four"
    elif u == 5: return "five"
    elif u == 6: return "six"
    elif u == 7: return "seven"
    elif u == 8: return "eight"
    elif u == 9: return "nine"
def ten(x, u):
    if x == 1:
        if u == 0:
            return "ten"
        elif u == 1: 
            return "eleven"
        elif u == 2: 
            return "twelve"
        elif u == 3: 
            return "thirteen"
        elif u == 4: 
            return "fourteen"
        elif u == 5: 
            return "fifteen"
        elif u == 6: 
            return "sixteen"
        elif u == 7: 
            return "seventeen"
        elif u == 8: 
            return "eighteen"
        elif u == 9: 
            return "nineteen"
    elif x == 2:
        return "twenty" + (" " + one(u) if u > 0 else "")
    elif x == 3: 
        return "thirty" + (" " + one(u) if u > 0 else "")
    elif x == 4:
        return "forty" + (" " + one(u) if u > 0 else "")
    elif x == 5: 
        return "fifty" + (" " + one(u) if u > 0 else "")
    elif x == 6: 
        return "sixty" + (" " + one(u) if u > 0 else "")
    elif x == 7: 
        return "seventy" + (" " + one(u) if u > 0 else "")
    elif x == 8: 
        return "eighty" + (" " + one(u) if u > 0 else "")
    elif x == 9: 
        return "ninety" + (" " + one(u) if u > 0 else "")
    else:
        return one(u)
def num(n):
    if n == 0:
        return "zero"
    x = n // 10
    u = n % 10
    return ten(x, u)
if 0 <= n <= 99:
    print(num(n))
else:
    print("error")
def _test():
    assert one(1) == "one"
    assert num(62) == "sixty two"
    print("All tests passed!")

_test() 



    
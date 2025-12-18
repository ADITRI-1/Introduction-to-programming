import random
def ra(n, m):
    x, y = 0, 0
    units = 0
    while x != n or y != m:
        if random.choice([True, False]):
            if x < n:
                step = random.randint(0, 5)
                x += step
            elif x > n:
                step = random.randint(0, 5)
                x -= step
        else:
            if y < m:
                step = random.randint(0, 5)
                y += step
            elif y > m:  
                step = random.randint(0, 5)
                y -= step
        units += step  

    return units


def avg(n, m, r):
    pre_avg = 0
    total_steps=0
    trials=0

    while True:
        steps=ra(n,m)
        total_steps+=steps
        trials+=1
        avg_steps = total_steps / trials
        if trials > 1 and pre_avg != 0 and (abs(avg_steps - pre_avg) / pre_avg) <= r:
            break
        pre_avg = avg_steps
    return avg_steps

n = int(input( ))
m = int(input( ))
print("Average Steps: ",avg(n, m, 0.1))


    
    
                   
                
        

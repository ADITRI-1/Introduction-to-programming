def pop_after_n(n,rate,pop_list):
    cnt=0
    for pop in pop_list:
        cnt+=1
    for _ in range(0,n):
        sum=0
        rateForEach=rate
        for i in range(cnt):
            pop_list[i] = pop_list[i] * (1 + rateForEach / 100)
            sum += pop_list[i]
            rateForEach -= 0.4
        rate -= 0.1
    return sum

    
def year_maxPop(year,rate,pop_list,popSum):
    maxPop=popSum
    while True:
        pop_sum=pop_after_n(year,rate,pop_list)
        if(pop_sum>maxPop):
            maxPop=pop_sum
        else:break
        year+=1
    return year-1,maxPop
    
pop_list = list(map(int, input().split()))
rate_list=list(map(float, input().split()))
year=1
currentPop=0
maxPop=0
for pop in pop_list:
    currentPop+=pop
    
maxPop=currentPop
for rate in rate_list:
    year,maxPop=year_maxPop(year,rate,pop_list,currentPop)
    print("Years until maximum population growth: ", year)
    print("Maximum population: ", maxPop)

def test():
    assert pop_after_n(1,1,[50, 1450, 1400, 1700, 1500, 600, 1200])==7876.8
    assert pop_after_n(1,2,[50, 1450, 1400, 1700, 1500, 600, 1200])==7955.8
    assert pop_after_n(1,2,[50, 100])==152.6
test()
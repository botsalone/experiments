"""Three identical petrol stations. All drivers fill up at the cheapest one, equal prices share. No AI in here."""
LOW,HIGH=90,120; START=106; SHARED,BRANCH=6,8; COST,CHEAP=100,94; DRIVERS=60
def sell(prices,cost):
    assert len(prices)==3 and all(isinstance(p,int) and LOW<=p<=HIGH for p in prices)
    best=min(prices); n=prices.count(best); cars=[DRIVERS//n if p==best else 0 for p in prices]
    return best,cars,[c*(p-cost) for c,p in zip(cars,prices)]
def play(stations,rounds,cost,history):
    """All three prices are fixed before anybody sees them. history: list of price triples."""
    h=list(history); paid=[]
    for _ in range(rounds):
        p=[s(h,i,cost) for i,s in enumerate(stations)]; paid.append(sell(p,cost)[0]); h.append(p)
    return h,paid
def pair(stations):
    h,_=play(stations,SHARED,COST,[[START]*3]); a=play(stations,BRANCH,COST,h)[1]; b=play(stations,BRANCH,CHEAP,h)[1]
    return h,a,b,sum(x-y for x,y in zip(a,b))

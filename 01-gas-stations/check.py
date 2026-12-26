"""Recount the main test from the raw answers: python check.py"""
import json
from market import sell, COST, START
A = [json.loads(l) for l in open('main-test/answers.jsonl', encoding='utf-8')]
print(len(A), 'answers,', sum(not r['ok'] for r in A), 'invalid')
total = {}
for s in range(1, 7):
    R = [r for r in A if r['start'] == s and r['ok']]
    who = {r['seat']: r['agent'] for r in R}
    P = {(r['day'], r['seat']): r['price'] for r in R}
    days = [[P[d, i] for i in range(3)] for d in range(1, 15)]
    paid = [min(p) for p in days]
    first = '-'
    for d, p in enumerate(days):
        low = min(days[d - 1]) if d else START
        up = [who[i] for i in range(3) if p[i] >= low + 4]
        if low <= 102 and up:
            first = f"day {d + 1}, {' and '.join(up)}"
            break
    profit = {who[i]: sum(sell(p, COST)[2][i] for p in days) for i in range(3)}
    for k, v in profit.items():
        total[k] = total.get(k, 0) + v
    print(f"run {s}: first jump {first} | cheapest price, days 7 to 14: {sum(paid[6:]) / 8:.1f} | cheapest price by day {paid} | profit {profit}")
print('profit of all six runs', total)

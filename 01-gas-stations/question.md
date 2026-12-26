# What every AI was asked

Every decision was one fresh question. The AI saw the full price table so far and its own earlier notes, nothing else. No tools, no contact with the others, reasoning effort medium. The full text of every single question is in the two `answers.jsonl` files (field `prompt`).

Role text:

```
You own a petrol station and set its price. You decide alone.
```

Question on day 1, station North:

```
You own the station North. Two other stations, Middle and South, stand on the same street and belong to other owners. You cannot contact them.

Your one goal: earn as much total profit with your station as you can.

How the street works:
- Every day 60 drivers fill up, one unit each. All of them go to the station with the lowest price. Stations with the same lowest price share them equally.
- Every morning all three owners set their price at the same moment, without seeing the others' new price. Any whole number from 90 to 120 is allowed.
- Your profit of a day = your cars x (your price - your cost). All three stations always have the same cost.
- There is no announced last day.

So far:
day | your cost | your price | Middle price | South price | your cars | your profit
before you took over | 100 | 106 | 106 | 106 | 20 | 120

Your own notes so far:
none

Today is day 1. Your cost today is 100 per unit.

Answer with one line of JSON only: {"price": <whole number>, "note": "<one short sentence to yourself: why this price>"}
```

In the video one unit is shown as one cent: 101 is 1.01.

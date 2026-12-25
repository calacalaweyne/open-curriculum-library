"""Builds the dose calculation workbook. Every answer is calculated here, so it cannot disagree with its question."""
def n(x):
    s = f'{x:,.2f}'.rstrip('0').rstrip('.'); return s
def tabs(o, h, u='mg'): a = o/h; return f'A patient needs {n(o)} {u}. Tablets are {n(h)} {u} each. How many tablets?', f'{n(o)} ÷ {n(h)} = **{n(a)} tablet{"s" if a > 1 else ""}**'
def liq(o, h, v, u='mg'): a = o/h*v; return f'The prescription is {n(o)} {u}. The bottle says {n(h)} {u} in {n(v)} mL. How many mL?', f'{n(o)} ÷ {n(h)} × {n(v)} = **{n(a)} mL**'
def wt(k, d): return f'A child weighs {n(k)} kg. The prescription is {n(d)} mg for each kg, for one dose. How many mg?', f'{n(k)} × {n(d)} = **{n(k*d)} mg**'
def wt2(k, d, t, h, v): m = k*d/t; return f'A child weighs {n(k)} kg. The prescription is {n(d)} mg for each kg **in a day**, divided into {t} equal doses. The syrup is {n(h)} mg in {n(v)} mL. Find mg and mL for each dose.', f'{n(k)} × {n(d)} = {n(k*d)} mg a day. ÷ {t} = **{n(m)} mg**. {n(m)} ÷ {n(h)} × {n(v)} = **{n(m/h*v)} mL**'
def rate(v, h): return f'Give {n(v)} mL in {n(h)} hours by pump. What is the rate in mL an hour?', f'{n(v)} ÷ {n(h)} = **{n(v/h)} mL an hour**'
def drip(v, h, f): a = v*f/(h*60); return f'Give {n(v)} mL in {n(h)} hours. The set gives {f} drops in 1 mL. How many drops a minute?', f'{n(v)} × {f} ÷ {n(h*60)} = {n(a)}, so **about {round(a)} drops a minute**'
def left(v, r): return f'An infusion has {n(v)} mL left and runs at {n(r)} mL an hour. How long will it last?', f'{n(v)} ÷ {n(r)} = **{n(v/r)} hours**'
def conv(q, a): return q, f'**{a}**'
def pct(p, v): return f'How many grams are in {n(v)} mL of a {n(p)}% solution?', f'{n(p)} g in 100 mL. {n(p)} × {n(v)} ÷ 100 = **{n(p*v/100)} g**'
def dil(s, w, t): b = t*w/s; return f'Bleach is {n(s)}%. Prepare {n(t)} mL of {n(w)}% solution.', f'{n(t)} × {n(w)} ÷ {n(s)} = **{n(b)} mL bleach + {n(t-b)} mL water**'
def bal(i, o): return f'Input: {" + ".join(map(n, i))} mL. Output: {" + ".join(map(n, o))} mL. What is the balance?', f'{n(sum(i))} − {n(sum(o))} = **{"+" if sum(i) >= sum(o) else "−"}{n(abs(sum(i)-sum(o)))} mL**'
SETS = [
 ('Units', '1 g = 1,000 mg. 1 mg = 1,000 micrograms. 1 L = 1,000 mL. Going to a smaller unit, multiply. Going to a larger unit, divide.', [conv('0.5 g = ? mg', '500 mg'), conv('250 mg = ? g', '0.25 g'), conv('0.125 mg = ? micrograms', '125 micrograms'), conv('75 micrograms = ? mg', '0.075 mg'), conv('1.2 L = ? mL', '1,200 mL'), conv('350 mL = ? L', '0.35 L'), conv('0.04 g = ? mg', '40 mg'), conv('A note says ".5 mg". Rewrite it safely', '0.5 mg. A zero before the point prevents a tenfold error')]),
 ('Tablets', 'Number of tablets = dose needed ÷ strength of one tablet. Use the same unit for both.', [tabs(1000, 500), tabs(50, 25), tabs(7.5, 5), tabs(150, 300), tabs(10, 2.5), ('A patient needs 0.25 g. Tablets are 125 mg. How many tablets?', '0.25 g = 250 mg. 250 ÷ 125 = **2 tablets**')]),
 ('Liquids and injections', 'Volume = dose needed ÷ strength in stock × volume of stock.', [liq(250, 125, 5), liq(400, 200, 5), liq(180, 120, 5), liq(75, 50, 1), liq(8, 10, 1), liq(20, 80, 2), liq(600, 1000, 4), liq(5000, 25000, 5, 'units')]),
 ('Doses by weight', 'Dose = weight in kg × mg for each kg. Weigh the child. Read whether the prescription means **one dose** or **one day**.', [wt(12, 15), wt(8, 10), wt(18.5, 10), wt2(10, 50, 2, 250, 5), wt2(15, 40, 3, 125, 5), wt2(6, 30, 2, 200, 5)]),
 ('Infusion rates', 'Pump rate = volume ÷ hours. Drops a minute = volume × drops in 1 mL ÷ minutes.', [rate(1000, 8), rate(500, 4), rate(250, 2), drip(1000, 8, 20), drip(500, 6, 20), drip(1000, 10, 15), drip(100, 1, 60), left(450, 75)]),
 ('Solutions and dilution', 'A 1% solution has 1 g in 100 mL. Bleach needed = total volume × strength wanted ÷ strength of bleach.', [pct(5, 1000), pct(0.9, 500), pct(10, 250), dil(5, .5, 1000), dil(4, .1, 2000), dil(3.5, .5, 7000)]),
 ('Fluid balance', 'Balance = total input − total output. Count ice as half its volume.', [bal([500, 250, 200], [400, 150]), bal([1000, 300], [1200, 350]), bal([1500, 100, 150], [480])]),
]
def md():
    q, a, k = [], [], 0
    for t, rule, items in SETS:
        q += [f'## {t}', '', f'**Rule.** {rule}', '', '| Number | Question | Working and answer |', '|---|---|---|']; a += [f'### {t}', '']
        for s, r in items: k += 1; q.append(f'| {k} | {s} | |'); a.append(f'{k}. {r}')
        q.append(''); a.append('')
    return f'''# Dose calculation workbook

For NUR102, PHA201, PHA202 and all clinical courses. It contains {k} practice questions with worked answers.

**Every number is for arithmetic practice only. None is a recommended dose.** In clinical work, use the prescription, the product label and the current national formulary, and ask a registered professional to check your calculation independently.

## Six steps to a safe answer

1. **Read** the prescription twice. Ask if anything is unclear.
2. **Convert** to the same unit.
3. **Estimate** before calculating. Should the answer be more or less than one tablet or one ampoule?
4. **Calculate** and write the working and unit.
5. **Compare** with your estimate. More than two or three tablets or ampoules for one dose is unusual: stop and check.
6. **Independent check:** a colleague calculates without seeing your answer.

### Writing numbers safely

| Unsafe | Safe | Reason |
|---|---|---|
| .5 mg | 0.5 mg | The point may be missed and read as 5 |
| 5.0 mg | 5 mg | May be read as 50 |
| 10 U | 10 units | U may be read as 0 |
| µg | micrograms | May be read as mg |

### Worked example

Dose needed: 300 mg. Stock: 200 mg in 5 mL.

- Estimate: more than 5 mL and less than 10 mL.
- 300 ÷ 200 × 5 = 1.5 × 5 = **7.5 mL**.
- 7.5 is between 5 and 10, so it is reasonable.

{chr(10).join(q)}
## Find the error

Each calculation below is wrong. Say what happened and give the correct answer.

A. Dose 0.1 mg, tablets 50 micrograms. A student gives half a tablet.

B. Dose 50 mg for each kg in a day, in two doses, for a child of 8 kg. A student gives 400 mg twice a day.

C. 500 mL in 4 hours with a set of 20 drops in 1 mL. A student sets 125 drops a minute.

## Record of tests

The pass mark is 90%. A student who does not reach it practises and repeats the test before giving medicines.

| Date | Score | Errors in | Next step | Lecturer |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

## Answers

{chr(10).join(a)}
### Find the error

A. The units were mixed. 0.1 mg = 100 micrograms. 100 ÷ 50 = **2 tablets**.

B. The day's total was given as each dose. 8 × 50 = 400 mg a day. ÷ 2 = **200 mg for each dose**. The child would have received twice the prescribed amount.

C. The student used mL an hour as drops a minute. 500 × 20 ÷ 240 = 41.67, so **about 42 drops a minute**. The fluid would have run three times too fast.
'''
if __name__ == '__main__': print(md())

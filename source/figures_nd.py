"""Original diagrams for NUT201 Nutrition and Dietetics. Loaded by figures.py. Each chapter runs in its own function, so that its helper names do not change those of other courses."""

# Chapter 1
# NUT201 chapter 1: food, culture and health
def _nd01():
    def tile(x, y, w, h, n, name, ex, fill):
        s = B(x, y, w, h, fill, 12, INK, 2)
        s += O(x+22, y+22, 15, '#fff', INK, 2) + T(x+22, y+22, str(n), 15, 700)
        s += T(x+w/2+10, y+60, name, 16, 700)
        s += T(x+w/2, y+h-40, ex, 15, 400)
        return s

    # ten food groups
    b = T(400, 30, 'Ten food groups: eat from at least five each day', 21, 700)
    g = [(1, 'Grains,|roots', 'maize, rice,|teff, cassava', '#ffe9a8'),
         (2, 'Pulses', 'beans, lentils,|cowpeas', '#e9c9a3'),
         (3, 'Nuts and|seeds', 'groundnuts,|sesame', '#f3d9b8'),
         (4, 'Dairy', 'camel, goat,|cow milk', '#e3effc'),
         (5, 'Meat and|fish', 'goat, chicken,|liver, fish', '#ffc9b5'),
         (6, 'Eggs', 'chicken or|duck eggs', '#fff4cf'),
         (7, 'Dark green|leaves', 'amaranth,|cassava leaves', '#a8dcbf'),
         (8, 'Vitamin A|fruit, veg', 'mango, carrot,|pumpkin', '#ffcf8f'),
         (9, 'Other|vegetables', 'tomato, okra,|cabbage', '#cfe9d9'),
         (10, 'Other|fruit', 'banana, dates,|guava', '#f7d6e6')]
    w, h = 144, 150
    for i, (n, name, ex, f) in enumerate(g):
        x = 22 + (i % 5)*152; y = 58 + (i//5)*164
        b += tile(x, y, w, h, n, name, ex, f)
    b += B(22, 400, 400, 62, '#fbe3dc', 12, HOT, 2) + T(222, 431, 'Count in no group: sugar, sweets,|tea, sodas, fried snacks', 15, 600)
    b += B(440, 400, 338, 62, MINT, 12, NAVY, 2) + T(609, 431, 'Women 15 to 49 years:|at least 5 of 10 (FAO, 2021)', 15, 700)
    save('nd01-groups', 1, 'Ten food groups: eat from at least five each day', 'Ten coloured tiles with local examples: grains and roots such as maize, rice, teff and cassava; pulses such as beans, lentils and cowpeas; nuts and seeds such as groundnuts and sesame; dairy from camels, goats and cows; meat and fish including liver; eggs; dark green leaves such as amaranth and cassava leaves; vitamin A-rich fruit and vegetables such as mango, carrot and pumpkin; other vegetables such as tomato, okra and cabbage; and other fruit such as banana, dates and guava. Sugar, sweets, tea, sodas and fried snacks count in no group. A woman aged 15 to 49 should eat from at least 5 of the 10 groups.', b, 480)

    # four pillars of food security, broken by drought
    b = T(400, 30, 'Food security stands on four pillars', 21, 700)
    b += P('M90 150 L400 64 L710 150 Z', NAVY) + T(400, 124, 'Food security', 20, 700, '#fff')
    pil = [('Availability', 'enough food|in the area', SUN), ('Access', 'money, land,|animals, prices', MINT),
           ('Utilisation', 'clean water,|good feeding', '#bcd9f5'), ('Stability', 'steady over|seasons, years', '#ffd2c2')]
    for i, (s, e, f) in enumerate(pil):
        x = 110 + i*150
        b += B(x, 160, 130, 196, f, 8, INK, 2) + T(x+65, 196, s, 16, 700) + T(x+65, 262, e, 15, 400)
    b += B(90, 360, 620, 22, '#9fb3c8', 4)
    # what drought does
    b += B(40, 400, 720, 120, '#fff7e0', 12, HOT, 2) + T(400, 424, 'A drought pushes on every pillar', 17, 700, '#b53c12')
    eff = ['crops fail,|no grain', 'animals sold|cheaply, prices up', 'dirty water,|diarrhoea', 'hungry months|get longer']
    for i, s in enumerate(eff):
        x = 175 + i*150
        b += T(x, 482, s, 15, 600)
    save('nd01-pillars', 1, 'Food security stands on four pillars', 'A roof marked food security rests on four pillars: availability, enough food in the area; access, money, land, animals and prices; utilisation, clean water and good feeding; and stability, steady over seasons and years. Below, a drought pushes on every pillar: crops fail and there is no grain; animals are sold cheaply while prices rise; water is dirty and diarrhoea rises; and the hungry months get longer.', b, 540)

_nd01()

# Chapter 2
# NUT201 chapter 2: energy, carbohydrate, fat and protein
def _nd02():
    # energy per gram, and a worked label
    b = T(400, 30, 'Fat gives more than twice the energy of carbohydrate', 21, 700)
    rows = [('Carbohydrate', 4, SUN), ('Protein', 4, MINT), ('Fat', 9, HOT), ('Alcohol', 7, '#c9b3e6'), ('Fibre', 2, '#cfe0c3')]
    x0, unit = 150, 32
    for i, (s, v, f) in enumerate(rows):
        y = 70 + i*58
        b += T(x0-12, y+20, s, 16, 700, INK, 'end')
        b += B(x0, y, v*unit, 40, f, 6, INK, 1.5)
        b += T(x0+v*unit+12, y+20, f'{v} kcal', 16, 700, INK, 'start')
    b += T(330, 372, 'kcal in 1 gram (FAO, 2003); 1 kcal = 4.184 kJ', 15, 400, NAVY)
    # worked example on the right
    rx = 540
    b += B(rx, 64, 240, 290, '#f4f8fd', 12, NAVY, 2)
    b += T(rx+120, 90, 'Fried snack, 100 g', 16, 700)
    lines = [('50 g carbohydrate', '× 4 = 200'), ('6 g protein', '× 4 = 24'), ('20 g fat', '× 9 = 180')]
    for i, (a, c) in enumerate(lines):
        y = 128 + i*50
        b += T(rx+16, y, a, 15, 600, INK, 'start') + T(rx+224, y+22, c, 15, 400, INK, 'end')
    b += L(rx+16, 268, rx+224, 268, c=NAVY, w=2)
    b += T(rx+120, 292, 'Total 404 kcal', 17, 700)
    b += T(rx+120, 328, 'Fat: 180 ÷ 404 = 45%', 15, 700, '#b53c12')
    b += B(40, 396, 720, 50, '#fbe3dc', 12, HOT, 2) + T(400, 421, 'WHO: fat 30% of energy or less, free sugars below 10%', 16, 700)
    save('nd02-energy', 2, 'Fat gives more than twice the energy of carbohydrate', 'Bars show the energy in 1 gram: carbohydrate 4 kcal, protein 4 kcal, fat 9 kcal, alcohol 7 kcal and fibre 2 kcal. A worked label for 100 g of a fried snack: 50 g carbohydrate times 4 is 200, 6 g protein times 4 is 24, 20 g fat times 9 is 180, total 404 kcal, of which fat gives 45 percent. WHO advises fat at 30 percent of energy or less and free sugars below 10 percent.', b, 466)

    # energy density of three cups of porridge
    b = T(400, 30, 'Thick porridge gives a small stomach more energy', 21, 700)
    def cup(cx, top, fill, label):
        s = P(f'M{cx-70} 120 L{cx+70} 120 L{cx+55} 300 L{cx-55} 300 Z', '#ffffff')
        s += P(f'M{cx-70+15*(top-120)/180:.1f} {top} L{cx+70-15*(top-120)/180:.1f} {top} L{cx+55} 300 L{cx-55} 300 Z', fill)
        s += L(cx-70, 120, cx-55, 300, cx+55, 300, cx+70, 120, c=INK, w=3)
        s += T(cx, 90, label, 16, 700)
        return s
    data = [(150, 'Thin|20 g flour', '#fdf3d0', '0.28', '70 kcal'), (400, 'Thick|50 g flour', '#f6dc8a', '0.70', '176 kcal'), (650, 'Thick + oil|+ groundnut paste', '#e9b85a', '1.03', '273 kcal')]
    for cx, lab, f, d, e in data:
        b += cup(cx, 140, f, lab)
        b += T(cx, 200, e, 17, 700) + T(cx, 236, 'in one cup', 15, 400)
        b += B(cx-80, 320, 160, 52, '#fff', 10, NAVY, 2) + T(cx, 346, f'{d} kcal per g', 16, 700, NAVY)
    b += B(40, 392, 720, 64, MINT, 12, NAVY, 2) + T(400, 424, 'WHO: food for a young child needs at least 0.8 kcal per g.|Test: the porridge stays on the spoon.', 16, 700)
    save('nd02-density', 2, 'Thick porridge gives a small stomach more energy', 'Three cups of 250 grams. Thin porridge made with 20 grams of maize flour gives 70 kcal, or 0.28 kcal per gram. Thick porridge made with 50 grams of flour gives 176 kcal, or 0.70 kcal per gram. Thick porridge with a teaspoon of oil and 10 grams of groundnut paste gives 273 kcal, or 1.03 kcal per gram. WHO advises at least 0.8 kcal per gram for a young child; the porridge should stay on the spoon.', b, 476)

_nd02()

# Chapter 3
# NUT201 chapter 3: vitamins, minerals and water
def _nd03():
    # five micronutrients: local foods and one tip
    b = T(400, 30, 'Five micronutrients from local foods', 21, 700)
    cards = [('Iron', 'liver, goat or|beef, fish,|beans, lentils,|green leaves', 'Tip: orange or|tomato with the|meal; tea later', '#ffc9b5'),
             ('Vitamin A', 'liver, egg yolk,|milk, mango,|pumpkin, carrot,|red palm oil', 'Tip: cook leaves|with a spoon|of oil', '#ffcf8f'),
             ('Iodine', 'iodised salt,|fish and|seafood', 'Tip: closed packet|marked iodised;|under 5 g a day', '#bcd9f5'),
             ('Zinc', 'meat, fish,|eggs, milk,|pulses, nuts,|seeds', 'Tip: soak or|ferment grains|and pulses', MINT),
             ('Vitamin D', 'sunlight on|the skin; oily|fish, egg yolk', 'Tip: daily time|outside: face,|hands, arms', SUN)]
    for i, (n, f, tip, c) in enumerate(cards):
        x = 18 + i*156
        b += B(x, 58, 146, 54, c, 10, INK, 2) + T(x+73, 85, n, 18, 700)
        b += B(x, 120, 146, 160, '#ffffff', 10, INK, 2) + T(x+73, 200, f, 15, 400)
        b += B(x, 288, 146, 110, '#f4f8fd', 10, NAVY, 2) + T(x+73, 343, tip, 15, 600, NAVY)
    b += B(18, 414, 764, 50, '#fbe3dc', 12, HOT, 2) + T(400, 439, 'Supplements and doses follow your national programme', 16, 700)
    save('nd03-sources', 3, 'Five micronutrients from local foods', 'Five cards. Iron: liver, goat or beef, fish, beans, lentils and green leaves; eat an orange or tomato with the meal and drink tea later. Vitamin A: liver, egg yolk, milk, mango, pumpkin, carrot and red palm oil; cook leaves with a spoon of oil. Iodine: iodised salt, fish and seafood; buy a closed packet marked iodised and use less than 5 grams a day. Zinc: meat, fish, eggs, milk, pulses, nuts and seeds; soak or ferment grains and pulses. Vitamin D: sunlight on the skin, oily fish and egg yolk; spend time outside daily with face, hands and arms in the sun. Supplements and doses follow the national programme.', b, 480)

    # water in and water out
    b = T(400, 30, 'Water in must equal water out', 21, 700)
    b += B(40, 62, 330, 210, '#e3effc', 12, SKY, 2) + T(205, 88, 'Water in', 18, 700, NAVY)
    b += T(205, 140, 'Drinks: about 80%|water, milk, soups, tea', 16, 600)
    b += T(205, 216, 'Food: about 20%|porridge, fruit, vegetables', 16, 600)
    b += B(430, 62, 330, 210, '#fff4cf', 12, '#c99a1e', 2) + T(595, 88, 'Water out', 18, 700, '#7a5a00')
    b += T(595, 140, 'Urine', 16, 600) + T(595, 176, 'Sweat and skin', 16, 600) + T(595, 212, 'Breath', 16, 600) + T(595, 248, 'Stool; more in diarrhoea', 16, 600)
    b += L(372, 167, 426, 167, c=NAVY, w=4, arr=True)
    # example in cups
    b += T(400, 304, 'Breastfeeding woman: (2.0 + 0.7) L × 80% = 2.16 L from drinks', 16, 700)
    for i in range(9):
        x = 170 + i*52
        b += P(f'M{x} 330 L{x+34} 330 L{x+30} 380 L{x+4} 380 Z', '#7fb3ea' if i < 8 else '#c9def5')
        b += L(x, 330, x+4, 380, x+30, 380, x+34, 330, c=NAVY, w=2)
    b += T(400, 404, 'about 9 cups of 250 mL a day; more in heat, work and fever', 15, 600, NAVY)
    # urine colour
    b += T(40, 448, 'Urine:', 16, 700, INK, 'start')
    cols = [('#fbf3c4', 'pale: enough'), ('#f2d36b', 'yellow: drink'), ('#c98a1a', 'dark: drink now')]
    for i, (c, s) in enumerate(cols):
        x = 120 + i*200
        b += B(x, 428, 40, 40, c, 6, INK, 1.5) + T(x+50, 448, s, 15, 600, INK, 'start')
    save('nd03-water', 3, 'Water in must equal water out', 'Water comes in from drinks, about 80 percent, and from food, about 20 percent. It goes out in urine, sweat and skin, breath and stool, more in diarrhoea. Example: a breastfeeding woman needs 2.0 plus 0.7 litres of total water, and 80 percent of 2.7 litres is 2.16 litres from drinks, about 9 cups of 250 millilitres a day, more in heat, work and fever. Urine colour: pale means enough, yellow means drink, dark means drink now.', b, 484)

_nd03()

# Chapter 4
# NUT201 chapter 4: nutritional assessment
def _nd04():
    def card(x, y, w, h, letter, head, lines, f, c):
        s = B(x, y, w, h, f, 14, c, 3)
        s += O(x+42, y+44, 26, c) + T(x+42, y+44, letter, 26, 700, '#fff')
        s += T(x+80, y+44, head, 19, 700, INK, 'start')
        s += T(x+24, y+h/2+34, lines, 15.5, 400, INK, 'start', 1.45)
        return s

    # the ABCD of assessment around the question "why?"
    b = T(400, 32, 'Four parts of a nutritional assessment', 22, 700)
    b += card(20, 62, 300, 150, 'A', 'Anthropometry', 'Weight, length, height|MUAC, BMI, weight change', SOFT, SKY)
    b += card(480, 62, 300, 150, 'B', 'Biochemical', 'Haemoglobin, glucose|phosphate before feeding', '#fff3c4', '#c79a00')
    b += card(20, 252, 300, 150, 'C', 'Clinical', 'Pallor, Bitot spots, goitre|oedema of both feet', '#ffe1d6', HOT)
    b += card(480, 252, 300, 150, 'D', 'Dietary', '24-hour recall, diet history|appetite, food beliefs', MINT, '#2f8f6d')
    b += O(400, 232, 62, NAVY) + T(400, 232, 'Why?', 22, 700, '#fff')
    for x1, y1, x2, y2 in [(322, 150, 352, 196), (478, 150, 448, 196), (322, 314, 352, 270), (478, 314, 448, 270)]:
        b += L(x1, y1, x2, y2, c=NAVY, w=3, arr=True)
    b += B(150, 422, 500, 44, '#f4f8fd', 10, '#9fb3c8', 2) + T(400, 444, 'E: environment: food at home, money, water, care', 16, 600, NAVY)
    save('nd04-abcd', 4, 'The ABCD of nutritional assessment', 'Four boxes around a circle that asks why. A, anthropometry: weight, length, height, MUAC, BMI and weight change. B, biochemical: haemoglobin, glucose and phosphate before feeding. C, clinical: pallor, Bitot spots, goitre and oedema of both feet. D, dietary: 24-hour recall, diet history, appetite and food beliefs. Below, E for environment: food at home, money, water and care.', b, 486)

    # reading one row of the WHO weight-for-height table, boys 85.0 cm
    b = T(400, 32, 'Read one row: boy, height 85.0 cm', 22, 700)
    vals = [('−3', 9.2), ('−2', 10.0), ('−1', 10.8), ('Median', 11.7), ('+1', 12.7), ('+2', 13.8), ('+3', 15.1)]
    x0, x1, k0, k1 = 60, 760, 7.8, 15.6
    def X(kg): return x0 + (kg-k0)/(k1-k0)*(x1-x0)
    bands = [(k0, 9.2, '#e05a3a'), (9.2, 10.0, '#ffd967'), (10.0, 13.8, '#bfe6d6'), (13.8, k1, '#cfe0f5')]
    for a, z, f in bands:
        b += B(X(a), 150, X(z)-X(a), 56, f, 0)
    b += B(x0, 150, x1-x0, 56, 'none', 0, INK, 2)
    for s, kg in vals:
        b += L(X(kg), 140, X(kg), 216, c=INK, w=2)
        b += T(X(kg), 122, s, 16, 700) + T(X(kg), 238, f'{kg:.1f}'.replace('.0', '.0'), 16, 600)
    b += T(x1, 262, 'weight in kg', 15, 400, INK, 'end')
    # labels under the bands
    b += T((X(k0)+X(9.2))/2, 300, 'Severe|wasting', 15.5, 700, '#b3300d')
    b += L((X(9.2)+X(10.0))/2, 254, (X(9.2)+X(10.0))/2, 330, c='#8a6a00', w=2) + T((X(9.2)+X(10.0))/2, 350, 'Moderate wasting', 15.5, 700, '#8a6a00')
    b += T((X(10.0)+X(13.8))/2, 300, 'Normal range', 15.5, 700, '#1d7a4c')
    b += T((X(13.8)+X(k1))/2, 300, 'Overweight', 15.5, 700, NAVY)
    # Malik's weight
    m = X(9.6)
    b += L(m, 76, m, 146, c=NAVY, w=4, arr=True) + T(m+12, 76, 'Malik 9.6 kg', 17, 700, NAVY, 'start')
    b += B(70, 380, 660, 64, '#f4f8fd', 10, '#9fb3c8', 2)
    b += T(400, 412, '9.6 is below 10.0 (−2) and not below 9.2 (−3):|moderate wasting', 16.5, 600)
    save('nd04-wfh', 4, 'Reading the weight-for-height table', 'A bar for a boy of height 85.0 cm, from the WHO table: minus 3 at 9.2 kg, minus 2 at 10.0 kg, minus 1 at 10.8 kg, median 11.7 kg, plus 1 at 12.7 kg, plus 2 at 13.8 kg and plus 3 at 15.1 kg. Below 9.2 is severe wasting, from 9.2 to below 10.0 moderate wasting, and above plus 2 overweight. An arrow shows Malik at 9.6 kg: moderate wasting.', b, 462)
_nd04()

# Chapter 5
# NUT201 chapter 5: pregnancy and breastfeeding
def _nd05():
    # total weight gain in pregnancy by BMI before pregnancy (IOM 2009)
    b = T(400, 32, 'Weight gain in pregnancy depends on BMI before it', 22, 700)
    x0, x1, kmax = 250, 770, 20
    def X(kg): return x0 + kg/kmax*(x1-x0)
    for k in range(0, 21, 5):
        b += L(X(k), 66, X(k), 336, c='#d5dfeb', w=2) + T(X(k), 358, f'{k} kg', 15.5, 600)
    rows = [('Underweight', 'BMI below 18.5', 12.5, 18, '#ffb08f'), ('Normal', 'BMI 18.5 to 24.9', 11.5, 16, MINT),
            ('Overweight', 'BMI 25 to 29.9', 7, 11.5, SUN), ('Obesity', 'BMI 30 or more', 5, 9, '#cfe0f5')]
    for i, (h, s, a, z, f) in enumerate(rows):
        y = 78 + i*64
        b += T(20, y+14, h, 17, 700, INK, 'start') + T(20, y+36, s, 15, 400, INK, 'start')
        b += B(X(a), y, X(z)-X(a), 44, f, 8, INK, 2) + T((X(a)+X(z))/2, y+22, f'{a:g} to {z:g}', 16, 700)
    b += B(60, 380, 680, 50, '#f4f8fd', 10, '#9fb3c8', 2)
    b += T(400, 405, 'Better food, not double food. Nobody tries to lose weight in pregnancy.', 16, 600, NAVY)
    save('nd05-gain', 5, 'Total weight gain in pregnancy by BMI before pregnancy', 'Four bars on a scale from 0 to 20 kg. Underweight, BMI below 18.5: gain 12.5 to 18 kg. Normal, BMI 18.5 to 24.9: 11.5 to 16 kg. Overweight, BMI 25 to 29.9: 7 to 11.5 kg. Obesity, BMI 30 or more: 5 to 9 kg. Source: Institute of Medicine, 2009. Better food, not double food; nobody tries to lose weight in pregnancy.', b, 446)

    # an iron-rich meal: iron foods plus vitamin C, tea and coffee between meals
    b = T(400, 32, 'Build a meal that gives more iron', 22, 700)
    def food(x, y, r, f, s):
        return O(x, y, r, f, INK, 2) + T(x, y+r+20, s, 15, 600)
    b += B(20, 60, 300, 230, '#ffe9e0', 14, HOT, 3) + T(170, 88, 'Iron foods', 19, 700, '#b3300d')
    b += food(80, 140, 24, '#8f2d1f', 'Liver, meat') + food(170, 140, 24, '#9fb3c8', 'Fish') + food(260, 140, 24, '#7a4a2a', 'Beans')
    b += food(110, 226, 24, '#2f8f6d', 'Green leaves') + food(230, 226, 24, '#d9b36b', 'Teff, millet')
    b += T(354, 182, '+', 40, 700, NAVY)
    b += B(390, 60, 220, 230, '#fff6cf', 14, '#c79a00', 3) + T(500, 88, 'Vitamin C', 19, 700, '#8a6a00') + T(500, 112, 'in the same meal', 15.5, 600, '#8a6a00')
    b += food(450, 160, 22, '#e0412b', 'Tomato') + food(550, 160, 22, '#ff9a1f', 'Orange') + food(450, 238, 20, '#9ccf5a', 'Guava') + food(550, 238, 20, '#f2e14c', 'Lemon')
    b += L(620, 175, 660, 175, c=NAVY, w=4, arr=True)
    b += B(668, 110, 120, 130, MINT, 14, '#2f8f6d', 3) + T(728, 175, 'More iron|taken up', 17, 700, '#1d7a4c')
    b += B(20, 320, 760, 92, '#f4f8fd', 12, '#9fb3c8', 2)
    b += O(70, 366, 24, '#6b4a2f', INK, 2) + T(70, 366, 'Tea', 15, 700, '#fff')
    b += T(116, 352, 'Tea, coffee and milk with the meal reduce plant iron.', 16.5, 600, INK, 'start')
    b += T(116, 382, 'Drink them between meals, not with the food.', 16.5, 700, NAVY, 'start')
    save('nd05-iron', 5, 'An iron-rich meal', 'Iron foods: liver and meat, fish, beans, green leaves, teff and millet. Plus vitamin C in the same meal: tomato, orange, guava, lemon. Together they give more iron taken up. Below: tea, coffee and milk with the meal reduce plant iron, so drink them between meals.', b, 430)
_nd05()

# Chapter 6
# NUT201 chapter 6: infant feeding
def _nd06():
    def E(cx, cy, rx, ry, f, s='none', sw=2): return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'

    # the ten steps, in two groups
    b = T(400, 30, 'Ten steps to successful breastfeeding (2018)', 22, 700)
    b += B(20, 52, 760, 112, '#f4f8fd', 14, '#9fb3c8', 2) + T(40, 74, 'How the hospital works', 16, 700, NAVY, 'start')
    top = [('1', 'Follow the Code; written|policy; monitoring'), ('2', 'Staff have the skills|to support breastfeeding')]
    for i, (n, s) in enumerate(top):
        x = 40 + i*370
        b += B(x, 88, 350, 64, '#fff', 10, SKY, 2) + O(x+32, 120, 20, SKY) + T(x+32, 120, n, 17, 700, '#fff') + T(x+64, 120, s, 15.5, 600, INK, 'start')
    b += T(40, 194, 'Care of mothers and babies', 16, 700, '#1d7a4c', 'start')
    care = [('3', 'Talk with pregnant|women and families'), ('4', 'Skin to skin at|once; feed early'), ('5', 'Help to start and|solve problems'), ('6', 'Only breast milk|unless needed'),
            ('7', 'Rooming-in|24 hours a day'), ('8', 'Respond to|feeding cues'), ('9', 'Teach the risks|of bottles, teats'), ('10', 'Plan discharge|and support')]
    for i, (n, s) in enumerate(care):
        x = 20 + (i % 4)*192; y = 210 + (i//4)*104
        b += B(x, y, 180, 90, MINT, 12, '#2f8f6d', 2) + O(x+24, y+24, 16, '#2f8f6d') + T(x+24, y+24, n, 15, 700, '#fff')
        b += T(x+90, y+60, s, 15, 600, INK)
    save('nd06-steps', 6, 'The Ten Steps to Successful Breastfeeding', 'Two groups of steps. How the hospital works: 1, follow the Code, have a written policy and monitoring; 2, staff have the skills to support breastfeeding. Care of mothers and babies: 3, talk with pregnant women and families; 4, skin to skin at once and feed early; 5, help to start and solve problems; 6, only breast milk unless medically needed; 7, rooming-in 24 hours a day; 8, respond to feeding cues; 9, teach the risks of bottles and teats; 10, plan discharge and support.', b, 430)

    # good and poor attachment, side view
    b = T(400, 30, 'Look at the mouth, the lip, the chin and the areola', 22, 700)
    def breast(ox):
        s = P(f'M{ox} 96 Q{ox+190} 110 {ox+205} 230 Q{ox+190} 350 {ox} 364 Z', '#f3cfae')
        s += E(ox+194, 230, 16, 50, '#9c5b38') + O(ox+211, 230, 8, '#8a4a2a')
        return s
    def head(cx, cy):
        return O(cx, cy, 66, '#e2ae84', '#8a5a3a', 2) + O(cx+4, cy-30, 5, INK) + E(cx+36, cy-2, 11, 17, '#d39a70', '#8a5a3a', 2)
    # good: head behind, then breast, then the wide mouth over the lower areola
    ox = 30
    b += B(20, 52, 370, 380, '#f2fbf6', 14, '#2f8f6d', 3) + T(205, 76, 'Good attachment', 19, 700, '#1d7a4c')
    b += head(ox+256, 240) + breast(ox)
    b += O(ox+204, 300, 14, '#e2ae84')
    b += P(f'M{ox+190} 200 L{ox+246} 240 L{ox+192} 286 Z', '#5a1f17') + P(f'M{ox+200} 214 L{ox+232} 240 L{ox+200} 270 Z', '#b8474a')
    b += L(ox+188, 198, ox+212, 194, c='#b5654a', w=6) + L(ox+194, 288, ox+182, 296, ox+180, 286, c='#b5654a', w=6)
    labs = [(ox+192, 186, ox+120, 132, 'More areola|above', 'end'), (ox+238, 236, ox+262, 130, 'Mouth|wide open', 'start'),
            (ox+182, 294, ox+110, 372, 'Lower lip|turned out', 'end'), (ox+212, 310, ox+236, 372, 'Chin touches|the breast', 'start')]
    for (x1, y1, x2, y2, s, a) in labs:
        b += L(x1, y1, x2, y2, c='#1d7a4c', w=2) + T(x2 + (-6 if a == 'end' else 6), y2 + (14 if y2 > 300 else -14), s, 15.5, 700, '#1d7a4c', a)
    # poor: only the nipple in a small mouth, chin away
    ox = 420
    b += B(410, 52, 370, 380, '#fff3ef', 14, HOT, 3) + T(595, 76, 'Poor attachment', 19, 700, '#b3300d')
    b += breast(ox) + head(ox+290, 214)
    b += P(f'M{ox+218} 222 L{ox+244} 230 L{ox+218} 238 Z', '#5a1f17')
    labs = [(ox+236, 228, ox+236, 128, 'Only the nipple|in the mouth', 'start'), (ox+246, 268, ox+222, 352, 'Chin away|from the breast', 'start'),
            (ox+190, 196, ox+120, 132, 'Areola|not in mouth', 'end')]
    for (x1, y1, x2, y2, s, a) in labs:
        b += L(x1, y1, x2, y2, c='#b3300d', w=2) + T(x2 + (-6 if a == 'end' else 6), y2 + (14 if y2 > 300 else -14), s, 15.5, 700, '#b3300d', a)
    b += T(595, 414, 'Sore nipples, hungry baby', 16, 700, '#b3300d')
    save('nd06-attach', 6, 'Good and poor attachment at the breast', 'Two side views of a baby at the breast. Good attachment: the mouth is wide open, the lower lip is turned out, the chin touches the breast and more of the dark areola shows above the mouth than below. Poor attachment: only the nipple is in the mouth, the chin is away from the breast and the areola is not in the mouth; this gives sore nipples and a hungry baby.', b, 446)
_nd06()

# Chapter 7
"""Original diagrams for NUT201 chapter 7: complementary feeding."""

def _nd07():
    # 1. how much, how often and how thick, by age
    def cup(x, y, level, colour):
        # a 250 mL cup drawn as a mug; level is the part filled (0 to 1)
        w, h = 110, 120
        s = B(x, y, w, h, '#ffffff', 14, NAVY, 4)
        fh = h*level
        s += B(x+4, y+h-fh-2 if level < 1 else y+4, w-8, fh-2 if level < 1 else h-8, colour, 10)
        s += f'<path d="M{x+w} {y+28}q34 0 34 32t-34 32" fill="none" stroke="{NAVY}" stroke-width="7"/>'
        for k, lab in [(0.5, '½'), (0.75, '¾')]:
            yy = y + h - h*k
            s += L(x-10, yy, x+6, yy, c='#7a8ea6', w=2) + T(x-16, yy, lab, 15, 700, '#3d5875', 'end')
        return s
    b = T(400, 30, 'How much, how often and how thick', 21, 700)
    cols = [('6 to 8 months', 0.5, 'Start: 2 to 3 tablespoons|then up to ½ cup', '2 to 3 meals', 'Thick porridge,|well mashed', SUN),
            ('9 to 11 months', 0.5, '½ cup', '3 to 4 meals', 'Finely chopped,|finger foods', '#ffb38a'),
            ('12 to 23 months', 0.875, '¾ to 1 cup', '3 to 4 meals', 'Family foods,|cut small', HOT)]
    for i, (age, lev, amt, meals, tex, f) in enumerate(cols):
        cx = 140 + i*260
        b += B(cx-118, 52, 236, 46, NAVY, 10) + T(cx, 75, age, 18, 700, '#fff')
        b += cup(cx-70, 118, lev, f)
        b += T(cx, 278, amt, 16, 700)
        b += B(cx-110, 312, 220, 40, SOFT, 8) + T(cx, 332, meals + ' a day', 16, 600)
        b += T(cx, 386, tex, 15)
    b += B(40, 422, 720, 40, MINT, 8) + T(400, 442, 'Plus 1 to 2 healthy snacks, and breast milk. Cup = 250 mL', 16, 600)
    save('nd07-ages', 7, 'How much, how often and how thick', 'Three age groups with a 250 mL cup for each. 6 to 8 months: start with 2 to 3 tablespoons and increase to half a cup, 2 to 3 meals a day, thick porridge and well-mashed food. 9 to 11 months: half a cup, 3 to 4 meals, finely chopped food and finger foods. 12 to 23 months: three quarters to one cup, 3 to 4 meals, family foods cut small. All ages: 1 to 2 snacks and breast milk.', b, 480)

    # 2. the eight food groups and the 5 of 8 rule
    b = T(400, 30, 'Eight food groups for children 6 to 23 months', 21, 700)
    g = [('1', 'Breast milk', 'Day and night', '#f6c9d6'),
         ('2', 'Grains, roots', 'Maize, millet, rice,|teff, cassava, yam', SUN),
         ('3', 'Pulses, nuts', 'Beans, lentils,|groundnut paste', '#d9c2a0'),
         ('4', 'Milk products', 'Cow, goat or camel|milk, yoghurt', '#d6e9fb'),
         ('5', 'Flesh foods', 'Meat, liver, fish,|small dried fish', '#f4a99a'),
         ('6', 'Eggs', 'Hen or duck eggs', '#ffe9a8'),
         ('7', 'Vitamin A-rich', 'Orange sweet potato,|pumpkin, green leaves', '#ffb38a'),
         ('8', 'Other fruit|and veg', 'Tomato, okra,|banana, citrus', MINT)]
    for i, (n, h, s, f) in enumerate(g):
        x = 30 + (i % 4)*188; y = 56 + (i // 4)*170
        b += B(x, y, 176, 156, f, 12) + O(x+28, y+30, 18, NAVY) + T(x+28, y+30, n, 17, 700, '#fff')
        b += T(x+54, y+30, h, 16, 700, a='start') + T(x+88, y+100, s, 15)
    b += B(30, 404, 740, 52, NAVY, 10) + T(400, 430, 'At least 5 of the 8 groups yesterday = minimum dietary diversity', 18, 700, '#fff')
    b += T(400, 482, 'Sweets, biscuits, soda and sweet tea count in no group. Source: WHO and UNICEF, 2021', 15, 400, '#3d5875')
    save('nd07-groups', 7, 'Eight food groups for young children', 'Eight coloured tiles: breast milk; grains, roots and tubers such as maize, millet, rice, teff, cassava and yam; pulses and nuts such as beans, lentils and groundnut paste; milk products of cow, goat or camel; flesh foods such as meat, liver and fish; eggs; vitamin A-rich foods such as orange sweet potato, pumpkin and green leaves; other fruits and vegetables. A banner says that at least 5 of the 8 groups eaten yesterday is minimum dietary diversity. Sweets, biscuits, soda and sweet tea count in no group.', b, 500)
_nd07()

# Chapter 8
"""Original diagrams for NUT201 chapter 8: undernutrition."""

def _nd08():
    # 1. UNICEF conceptual framework (2020), drawn as three levels below the outcome
    b = T(400, 28, 'Why children are well nourished, or not', 21, 700)
    b += B(150, 50, 500, 56, NAVY, 12) + T(400, 78, 'Good nutrition for children and women', 18, 700, '#fff')
    rows = [('Immediate', [('Diets', 'Enough, varied,|safe food'), ('Care', 'Feeding, hygiene,|health care')], SUN, 2),
            ('Underlying', [('Food', 'Food, water,|food security'), ('Practices', 'Breastfeeding,|feeding, hygiene'), ('Services', 'Health, water,|social protection')], '#ffb38a', 3),
            ('Enabling', [('Resources', 'Money, land,|people, climate'), ('Norms', 'Gender, culture,|social norms'), ('Governance', 'Laws, plans,|budgets')], MINT, 3)]
    for r, (lev, items, f, n) in enumerate(rows):
        y = 140 + r*118
        b += B(20, y, 120, 92, f, 10) + T(80, y+46, lev, 17, 700)
        w = 600/n
        for i, (h, s) in enumerate(items):
            x = 160 + i*w
            b += B(x, y, w-16, 92, '#fff', 10, f, 3) + T(x+(w-16)/2, y+24, h, 17, 700) + T(x+(w-16)/2, y+62, s, 15)
        b += L(400, y-4, 400, y-26, c=NAVY, w=3, arr=True) if r == 0 else L(400, y-4, 400, y-24, c=NAVY, w=3, arr=True)
    b += T(400, 512, 'Each level shapes the one above it. Source: UNICEF conceptual framework, 2020', 15, 400, '#3d5875')
    save('nd08-framework', 8, 'Causes of undernutrition at three levels', 'Good nutrition for children and women sits at the top. Below it are the immediate determinants, diets and care; the underlying determinants, food, practices and services; and the enabling determinants, resources, norms and governance. Each level shapes the one above it.', b, 530)

    # 2. the cycle of infection and undernutrition
    import math
    b = T(400, 28, 'Infection and undernutrition feed each other', 21, 700)
    cx, cy, rx, ry = 400, 250, 250, 150
    steps = [('Infection', 'diarrhoea, measles,|malaria, pneumonia', HOT, '#fff'),
             ('Less food in,|more lost', 'poor appetite, vomiting,|fever uses energy', SUN, INK),
             ('Weight loss,|slow growth', 'wasting, stunting,|low micronutrients', '#ffb38a', INK),
             ('Weak defences', 'gut and immune|system harmed', SKY, '#fff')]
    ang = [-90, 0, 90, 180]
    for i in range(4):
        a0, a1 = ang[i]+22, ang[i]+68
        pts = []
        for d in range(int(a0), int(a1)+1, 4):
            pts += [cx+rx*math.cos(math.radians(d)), cy+ry*math.sin(math.radians(d))]
        b += L(*pts, c=NAVY, w=4, arr=True)
    for i, (h, s, f, c) in enumerate(steps):
        x = cx + rx*math.cos(math.radians(ang[i])); y = cy + ry*math.sin(math.radians(ang[i]))
        b += B(x-110, y-48, 220, 96, f, 14) + T(x, y-18 if '|' in h else y-14, h, 17, 700, c) + T(x, y+26 if '|' in h else y+20, s, 15, 400, c)
    b += T(400, 250, 'Break the cycle:|feed during and after illness,|vaccines, ORS and zinc,|clean water', 16, 600)
    save('nd08-cycle', 8, 'The cycle of infection and undernutrition', 'A circle of four steps: infection such as diarrhoea, measles, malaria or pneumonia; less food taken in and more lost; weight loss and slow growth; weak defences, which lead to the next infection. In the centre: break the cycle with feeding during and after illness, vaccines, oral rehydration solution and zinc, and clean water.', b, 470)
_nd08()

# Chapter 9
"""Original diagrams for NUT201 chapter 9: severe acute malnutrition."""

def _nd09():
    # 1. where to treat: the decision after the first assessment
    def box(x, y, w, h, s, f, c=INK, z=16, k=700):
        return B(x, y, w, h, f, 12) + T(x+w/2, y+h/2, s, z, k, c)
    b = T(400, 28, 'Where is the child treated?', 21, 700)
    b += box(230, 50, 340, 66, 'Child 6 to 59 months with SAM:|MUAC below 11.5 cm, −3 z or oedema', NAVY, '#fff', 16)
    b += L(400, 118, 400, 146, c=NAVY, w=3, arr=True)
    b += box(170, 150, 460, 86, 'Danger sign, medical complication|or oedema +++ ?', SOFT, INK, 17)
    b += L(630, 193, 668, 193, c=NAVY, w=3, arr=True) + T(649, 178, 'Yes', 15, 700)
    b += box(672, 150, 110, 86, 'Inpatient|care', HOT, '#fff', 17)
    b += L(400, 238, 400, 270, c=NAVY, w=3, arr=True) + T(424, 254, 'No', 15, 700, a='start')
    b += box(170, 274, 460, 86, 'Appetite test: quiet place, carer|feeds RUTF, water, no force', SUN, INK, 16)
    b += L(630, 317, 668, 317, c=NAVY, w=3, arr=True) + T(649, 302, 'Fails', 15, 700)
    b += box(672, 274, 110, 86, 'Inpatient|care', HOT, '#fff', 17)
    b += L(400, 362, 400, 394, c=NAVY, w=3, arr=True) + T(424, 378, 'Passes, alert and well', 15, 700, a='start')
    b += box(170, 398, 460, 72, 'Outpatient care: RUTF at home,|antibiotic course, visits every 1 to 2 weeks', MINT, INK, 16)
    b += T(400, 500, 'If in doubt, admit. Sources: WHO 2013 and 2023; follow your national protocol', 15, 400, '#3d5875')
    save('nd09-decide', 9, 'Where is the child with severe acute malnutrition treated?', 'Flow chart. A child of 6 to 59 months with severe acute malnutrition is first checked for danger signs, medical complications or oedema +++; if any is present, the child goes to inpatient care. If not, an appetite test with RUTF is done in a quiet place; a child who fails goes to inpatient care. A child who passes and is alert and well is treated as an outpatient with RUTF at home, an antibiotic course and visits every 1 to 2 weeks. If in doubt, admit.', b, 520)

    # 2. the ten steps over time
    b = T(400, 26, 'Ten steps of inpatient care over time', 21, 700)
    X0, X1, X2 = 270, 500, 780   # start of stabilisation, start of rehabilitation, end
    b += B(X0, 48, X1-X0-4, 50, NAVY, 8) + T((X0+X1)/2, 73, 'Stabilisation|about week 1', 15, 700, '#fff')
    b += B(X1+4, 48, X2-X1-4, 50, '#1b5fae', 8) + T((X1+X2)/2+2, 73, 'Rehabilitation|about weeks 2 to 6', 15, 700, '#fff')
    st = [('1. Hypoglycaemia', X0, X0+115, HOT, ''), ('2. Hypothermia', X0, X0+115, HOT, ''), ('3. Dehydration', X0, X0+115, HOT, ''),
          ('4. Electrolytes', X0, X2, SUN, ''), ('5. Infection', X0, X1, SUN, ''),
          ('6. Micronutrients', X0, X1, SUN, 'no iron'), ('7. Cautious feeding', X0, X1, SUN, 'F-75'),
          ('8. Catch-up growth', X1+4, X2, MINT, 'F-100 or RUTF'), ('9. Stimulation, play', X0, X2, '#d6e9fb', ''),
          ('10. Prepare follow-up', X1+4, X2, MINT, '')]
    for i, (h, a, e, f, s) in enumerate(st):
        y = 112 + i*40
        b += T(20, y+15, h, 16, 600, a='start') + B(a, y, e-a, 30, f, 8)
        if s: b += T((a+e)/2, y+15, s, 15, 600)
        if i == 5: b += B(X1+4, y, X2-X1-4, 30, MINT, 8) + T((X1+X2)/2, y+15, 'with iron', 15, 600)
    b += L(X1, 104, X1, 516, c='#7a8ea6', w=2, dash='6 6')
    b += T(400, 540, 'Timing is approximate. Sources: WHO 1999, 2003 and 2013', 15, 400, '#3d5875')
    save('nd09-steps', 9, 'Ten steps of inpatient care over time', 'Ten bars on a time line. In stabilisation, about the first week: hypoglycaemia, hypothermia and dehydration in the first days; infection, micronutrients without iron, and cautious feeding with F-75 through the week. Electrolytes and stimulation with play continue through both phases. In rehabilitation, about weeks 2 to 6: micronutrients with iron, catch-up growth with F-100 or RUTF, and preparing for follow-up.', b, 560)
_nd09()

# Chapter 10
# Chapter 10
def _nd10():
    # NUT201 chapter 10: overweight, heart disease and diabetes
    def bx(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'):
        return B(x, y, w, h, f, 10, st, 2) + T(x+w/2, y+h/2, s, z, k, c)

    # 1. sugar in one day, counted in teaspoons
    b = T(400, 30, 'Count the teaspoons: free sugar in one day', 21, 700)
    rows = [(100, "Mrs. Saida's day|93 g", [SUN]*10 + [HOT]*13, '23'),
            (190, 'WHO limit: under 10%|(2,000 kcal: 50 g)', [MINT]*12, '12'),
            (280, 'Better: under 5%|(25 g)', ['#7cc3a8']*6, '6')]
    for y, s, cols, n in rows:
        b += T(30, y, s, 16, 700, INK, 'start')
        for i, c in enumerate(cols):
            b += O(250 + i*21, y, 9, c, INK, 1.5)
        b += T(250 + len(cols)*21 + 8, y, n, 18, 700, NAVY, 'start')
    b += O(262, 330, 9, SUN, INK, 1.5) + T(280, 330, 'tea: 5 cups × 2 spoons', 15, 600, INK, 'start')
    b += O(500, 330, 9, HOT, INK, 1.5) + T(518, 330, 'one 500 mL soda: 53 g', 15, 600, INK, 'start')
    b += bx(40, 360, 340, 56, 'One level teaspoon ≈ 4 g|grams ÷ 4 = teaspoons', SOFT, 15)
    b += bx(420, 360, 340, 56, 'Salt: under 5 g a day|salt = sodium × 2.5', '#ffe3d6', 15)
    save('nd10-swaps', 10, 'Free sugar in one day, in teaspoons', 'Three rows of teaspoons drawn as circles. Mrs. Saida drinks 23 teaspoons of free sugar a day: 10 from five cups of sweet tea and 13 from one 500 mL soda, 93 g in all. The WHO limit of under 10% of energy is 12 teaspoons on 2,000 kcal, and under 5% is 6 teaspoons. One level teaspoon holds about 4 g. Salt should be under 5 g a day, and salt equals sodium times 2.5.', b, 440)

    # 2. the plate method with local foods
    b = T(400, 30, 'The plate method with local foods', 21, 700)
    cx, cy, r = 290, 250, 175
    b += O(cx, cy, r + 14, '#f2f5f9', '#9fb3c8', 3)
    b += f'<path d="M{cx} {cy-r} A{r} {r} 0 0 0 {cx} {cy+r} Z" fill="{MINT}" stroke="{INK}" stroke-width="2"/>'
    b += f'<path d="M{cx} {cy} L{cx} {cy-r} A{r} {r} 0 0 1 {cx+r} {cy} Z" fill="#ffd2bf" stroke="{INK}" stroke-width="2"/>'
    b += f'<path d="M{cx} {cy} L{cx+r} {cy} A{r} {r} 0 0 1 {cx} {cy+r} Z" fill="{SUN}" stroke="{INK}" stroke-width="2"/>'
    b += T(cx-88, cy-40, 'HALF:|vegetables', 18, 700)
    b += T(cx-88, cy+40, 'greens, cabbage,|okra, tomato,|carrot, eggplant', 15, 400)
    b += T(cx+82, cy-92, 'QUARTER:|protein', 17, 700)
    b += T(cx+82, cy-36, 'beans, lentils,|fish, eggs', 15, 400)
    b += T(cx+82, cy+48, 'QUARTER:|staple', 17, 700)
    b += T(cx+76, cy+104, 'rice, maize,|cassava, teff', 15, 400)
    # water glass and fruit
    gx = 560
    b += f'<path d="M{gx} 110 L{gx+60} 110 L{gx+52} 210 L{gx+8} 210 Z" fill="#cfe4fb" stroke="{INK}" stroke-width="2"/>'
    b += T(gx+30, 235, 'Water to drink', 16, 700)
    b += O(gx+150, 160, 34, '#ffa94d', INK, 2) + L(gx+150, 126, gx+156, 112, c='#2fa36b', w=4)
    b += T(gx+150, 235, 'A fruit', 16, 700)
    b += bx(520, 280, 260, 64, 'Staple: about one fist|Protein: about one palm', SOFT, 15)
    b += bx(520, 360, 260, 64, 'Shared plate? Start from|the vegetable side', '#e8f6ef', 15)
    save('nd10-plate', 10, 'The plate method with local foods', 'A plate divided in three. Half is vegetables such as greens, cabbage, okra, tomato, carrot and eggplant. A quarter is protein food such as beans, lentils, fish and eggs. A quarter is staple food such as rice, maize meal, cassava and teff. Beside the plate are a glass of water and a fruit. Notes: the staple is about one fist and the protein about one palm; on a shared plate, start from the vegetable side.', b, 470)

    # 3. a fasting day: share of energy at each meal
    b = T(400, 30, 'A Ramadan day with diabetes: share the energy', 21, 700)
    y = 250
    b += B(175, y-14, 330, 28, '#e6ebf1', 8) + T(340, y, 'Fasting: no food or drink', 15, 700, NAVY)
    b += L(40, y, 172, y, c=NAVY, w=4) + L(508, y, 760, y, c=NAVY, w=4)
    pts = [(120, 'Suhoor', 'before dawn,|as late as possible', '30 to 40%', '540 to 720 kcal', SKY),
           (550, 'Iftar', 'at sunset', '40 to 50%', '720 to 900 kcal', HOT),
           (700, 'Snack', 'at night,|if needed', '10 to 20%', '180 to 360 kcal', MINT)]
    for x, name, when, pc, kc, f in pts:
        b += O(x, y, 14, f, INK, 2)
        b += B(x-62, 64, 124, 120, '#fff', 10, f, 3) + T(x, 88, name, 17, 700) + T(x, 120, pc, 18, 700, NAVY) + T(x, 152, kc, 15, 600)
        b += L(x, 184, x, y-16, c='#9fb3c8', w=2)
        b += T(x, y+44, when, 15, 600)
    b += T(400, 340, 'Example: 1,800 kcal a day (IDF-DAR Ramadan Nutrition Plan)', 16, 700, NAVY)
    b += bx(40, 368, 340, 56, 'Iftar: water and 1 to 2 dates|first, then a plated meal', SOFT, 15)
    b += bx(420, 368, 340, 56, 'A finger-prick test does|not break the fast', '#ffe3d6', 15)
    save('nd10-fast', 10, 'A Ramadan day with diabetes: share of the energy', 'A timeline of one fasting day. Suhoor before dawn, as late as possible, gives 30 to 40% of the energy, 540 to 720 kcal of 1,800. Then the fast, with no food or drink. Iftar at sunset gives 40 to 50%, 720 to 900 kcal. A snack at night, if needed, gives 10 to 20%, 180 to 360 kcal. Notes: start iftar with water and one or two dates, then a plated meal; a finger-prick test does not break the fast.', b, 440)

_nd10()

# Chapter 11
# Chapter 11
def _nd11():
    # NUT201 chapter 11: diet in illness
    def bx(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'):
        return B(x, y, w, h, f, 10, st, 2) + T(x+w/2, y+h/2, s, z, k, c)

    # 1. protein in kidney and liver disease, g per kg a day
    b = T(400, 30, 'Protein in kidney and liver disease (g per kg a day)', 21, 700)
    X0, K = 290, 280          # x of 0 g/kg, pixels per g/kg
    def gx(v): return X0 + v*K
    top, bot = 70, 400
    for v in (0, 0.4, 0.8, 1.2, 1.6):
        b += L(gx(v), top, gx(v), bot, c='#d5dee8', w=1.5) + T(gx(v), bot+22, f'{v:.1f}', 15, 600)
    rows = [(110, 'CKD G3 to G5, strict|low diet (KDOQI 2020)', 0.55, 0.8, SUN, 'only with a dietitian'),
            (190, 'CKD G3 to G5|(KDIGO 2024)', 0.77, 0.83, NAVY, ''),
            (270, 'On dialysis|(KDOQI 2020)', 1.0, 1.2, SKY, ''),
            (350, 'Cirrhosis|(EASL 2019)', 1.2, 1.5, '#2fa36b', 'do not cut, even if confused')]
    for y, s, a, c, f, note in rows:
        b += T(20, y, s, 15, 700, INK, 'start')
        b += B(gx(a), y-16, gx(c)-gx(a), 32, f, 6)
        if note:
            b += T(gx(c)+10, y, note, 15, 600, INK, 'start') if c < 1.3 else T(gx(a)-10, y, note, 15, 600, INK, 'end')
    b += T(gx(0.8), 222, '0.8', 15, 700, NAVY)
    b += L(gx(1.3), 170, gx(1.3), 210, c=HOT, w=4) + T(gx(1.3)+10, 190, 'avoid above 1.3', 15, 700, '#b53c12', 'start')
    b += T(400, bot+50, 'Children and frail older people: do not cut protein', 16, 700, NAVY)
    save('nd11-protein', 11, 'Protein in kidney and liver disease', 'A bar chart of protein in grams per kg each day. Chronic kidney disease G3 to G5: a strict low diet of 0.55 to 0.8 g/kg only with a dietitian (KDOQI 2020); the usual advice is about 0.8 g/kg, and avoid above 1.3 (KDIGO 2024). On dialysis: 1.0 to 1.2 g/kg. Cirrhosis: 1.2 to 1.5 g/kg, not cut even with confusion. Children and frail older people should not have protein cut.', b, 480)

    # 2. choosing the route of feeding, and the refeeding check
    b = T(400, 30, 'Choosing how to feed', 21, 700)
    b += bx(40, 60, 380, 64, 'Can the person eat and|swallow safely?', SOFT, 17, 700)
    b += L(420, 92, 470, 92, c=INK, w=3, arr=True) + T(445, 78, 'Yes', 15, 700, '#1d7a4c')
    b += bx(480, 60, 290, 64, 'Food by mouth: help, soft food,|snacks, oral supplements', '#e8f6ef', 15)
    b += L(230, 124, 230, 168, c=INK, w=3, arr=True) + T(250, 146, 'No', 15, 700, '#b53c12', 'start')
    b += bx(40, 172, 380, 64, 'Does the gut work?', SOFT, 17, 700)
    b += L(420, 204, 470, 204, c=INK, w=3, arr=True) + T(445, 190, 'No', 15, 700, '#b53c12')
    b += bx(480, 172, 290, 64, 'Parenteral nutrition|(into a vein): specialist team', '#ffe3d6', 15)
    b += L(230, 236, 230, 280, c=INK, w=3, arr=True) + T(250, 258, 'Yes', 15, 700, '#1d7a4c', 'start')
    b += bx(40, 284, 730, 64, 'Tube feeding: nasogastric for a short time; gastrostomy if 4 weeks or more.|Prove the position with pH paper before each use; head up', '#e3effc', 15)
    b += L(400, 348, 400, 380, c=INK, w=3, arr=True)
    b += B(40, 384, 730, 110, '#fff4cc', 10, SUN, 3)
    b += T(405, 410, 'Before the first feed: is there refeeding risk?', 17, 700)
    b += T(405, 440, 'BMI under 16, weight loss over 15%, or little food for over 10 days (any one)', 15, 600)
    b += T(405, 470, 'Then: start low (NICE: at most 10 kcal/kg a day), thiamine, check K, phosphate, Mg', 15, 600)
    save('nd11-tube', 11, 'Choosing how to feed', 'A flow chart. If the person can eat and swallow safely, give food by mouth with help, soft food, snacks and oral supplements. If not, and the gut does not work, a specialist team gives parenteral nutrition into a vein. If the gut works, use tube feeding: nasogastric for a short time, gastrostomy if 4 weeks or more, proving the position with pH paper before each use and keeping the head up. Before the first feed, check refeeding risk: BMI under 16, weight loss over 15% or little food for over 10 days. Then start low, at most 10 kcal per kg a day by NICE, give thiamine and check potassium, phosphate and magnesium.', b, 510)

_nd11()

# Chapter 12
# Chapter 12
def _nd12():
    # NUT201 chapter 12: food safety and nutrition programs
    def bx(x, y, w, h, s, f=SOFT, z=16, k=600, c=INK, st='none'):
        return B(x, y, w, h, f, 10, st, 2) + T(x+w/2, y+h/2, s, z, k, c)

    # 1. the five keys and the temperature scale
    b = T(400, 30, 'Five keys to safer food, with their numbers', 21, 700)
    keys = [('1', 'Keep|clean', 'hands, surfaces|and tools', SKY),
            ('2', 'Separate raw|and cooked', 'own knife|and board', '#2fa36b'),
            ('3', 'Cook|thoroughly', 'stews to the|boil, 70 °C', HOT),
            ('4', 'Safe|temperatures', 'cooked food out|2 hours at most', '#c9302c'),
            ('5', 'Safe water|and foods', 'boiled milk,|washed fruit', NAVY)]
    for i, (n, h, s, f) in enumerate(keys):
        x = 20 + i*154
        b += B(x, 58, 144, 176, '#fff', 12, f, 3)
        b += O(x+72, 88, 20, f) + T(x+72, 88, n, 18, 700, '#fff')
        b += T(x+72, 142, h, 16, 700) + T(x+72, 198, s, 15, 400)
    # temperature scale 0 to 80 degrees C
    X0, K, y = 60, 8.5, 300
    def tx(c): return X0 + c*K
    b += B(tx(0), y, tx(5)-tx(0), 40, SKY, 4) + B(tx(5), y, tx(60)-tx(5), 40, '#f6b3ae', 4) + B(tx(60), y, tx(80)-tx(60), 40, SUN, 4)
    b += T((tx(5)+tx(60))/2, y+20, 'Danger zone: germs grow fast', 16, 700, '#7a1d18')
    for c in (0, 5, 60, 70, 80):
        b += L(tx(c), y+40, tx(c), y+50, c=INK, w=2) + T(tx(c), y+66, f'{c} °C', 15, 600)
    b += L(tx(70), y-6, tx(70), y+46, c=INK, w=3)
    b += T(tx(0), y-16, 'Cold: below 5 °C', 15, 700, '#1b5fa8', 'start')
    b += T(tx(80), y-16, 'Hot: above 60 °C', 15, 700, '#8a6400', 'end')
    b += bx(140, 392, 520, 44, 'Keep food below 5 °C or above 60 °C', SOFT, 16, 700)
    save('nd12-keys', 12, 'Five keys to safer food, with their numbers', 'Five tiles: 1 keep hands, surfaces and tools clean; 2 separate raw and cooked food, with their own knife and board; 3 cook thoroughly, bringing stews to the boil so all parts reach 70 °C; 4 keep safe temperatures, with cooked food out for 2 hours at most; 5 use safe water and foods, such as boiled milk and washed fruit. Below, a temperature scale from 0 to 80 °C: below 5 °C is cold and safe, 5 to 60 °C is the danger zone where germs grow fast, and above 60 °C is hot and safe.', b, 456)

    # 2. an example general ration and the Sphere standard
    b = T(400, 30, 'An example ration: 2,176 kcal per person per day', 21, 700)
    foods = [('Maize grain', 450, 1575, '#f4c542'), ('Beans', 50, 168, '#b5651d'), ('Oil (fortified)', 25, 221, HOT),
             ('Corn-soya blend', 40, 152, '#2fa36b'), ('Sugar', 15, 60, SKY)]
    S, x = 0.33, 40
    for name, g, k, f in foods:
        b += B(x, 70, k*S, 60, f, 0, '#fff', 2); x += k*S
    b += T(40 + 1575*S/2, 100, '1,575 kcal', 17, 700)
    x21 = 40 + 2100*S
    b += L(x21, 58, x21, 142, c=INK, w=3, dash='6 5')
    b += T(x21, 162, 'Sphere: 2,100', 15, 700, INK, 'end')
    for i, (name, g, k, f) in enumerate(foods + [('Iodized salt', 5, 0, '#ffffff')]):
        yy = 200 + i*34
        b += B(40, yy-12, 24, 24, f, 4, INK, 1.5)
        b += T(76, yy, f'{name}, {g} g', 16, 600, INK, 'start') + T(420, yy, f'{k:,} kcal', 16, 700, NAVY, 'end')
    b += L(40, 400, 420, 400, c=INK, w=2) + T(76, 420, 'Total, 585 g', 16, 700, INK, 'start') + T(420, 420, '2,176 kcal', 16, 700, NAVY, 'end')
    b += B(470, 196, 300, 96, '#e8f6ef', 10, '#2fa36b', 2) + T(620, 224, 'Protein: 63 g', 17, 700) + T(620, 252, '253 kcal = 11.6%', 16, 600) + T(620, 276, 'standard 10 to 12%', 15, 400)
    b += B(470, 310, 300, 96, '#fff4cc', 10, SUN, 2) + T(620, 338, 'Fat: 46 g', 17, 700) + T(620, 366, '416 kcal = 19.1%', 16, 600) + T(620, 390, 'at least 17%', 15, 400)
    save('nd12-ration', 12, 'An example general ration and the Sphere standard', 'A bar shows the energy of an example ration per person per day: maize grain 450 g gives 1,575 kcal, beans 50 g 168 kcal, fortified oil 25 g 221 kcal, corn-soya blend 40 g 152 kcal, sugar 15 g 60 kcal and iodized salt 5 g none. The total of 585 g gives 2,176 kcal, just above the Sphere standard of 2,100 kcal. Protein is 63 g, 11.6% of energy, within the standard of 10 to 12%. Fat is 46 g, 19.1% of energy, above the standard of 17%.', b, 440)

_nd12()

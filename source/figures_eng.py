"""Original diagrams for ENG101. Loaded by figures.py."""
# 1 word card and notebook entry
def _num(x, y, n): return O(x, y, 17, INK) + T(x, y, str(n), 19, 700, '#fff')
b = T(180, 24, 'Word card: front', 21, 700) + T(620, 24, 'Word card: back', 21, 700)
b += B(30, 46, 300, 200, '#fff', 14, INK, 3) + _num(60, 76, 1) + T(180, 146, 'patient', 42, 700)
b += L(342, 146, 446, 146, w=5, arr=True) + T(395, 104, 'Say it,|then turn', 18, 700)
b += B(470, 46, 300, 200, SOFT, 14, INK, 3)
for n, y, s in [(2, 74, 'noun (also adjective)'), (3, 116, 'PA-tient'), (4, 158, 'your language: .........'), (5, 208, 'The patient sits|near the window.')]: b += _num(500, y, n) + T(530, y, s, 19, 700 if n == 3 else 400, a='start')
b += T(400, 278, 'The same five parts in your notebook', 21, 700) + B(30, 300, 740, 222, '#fff', 14, INK, 3) + L(292, 300, 292, 522, w=2)
for i, (h, s) in enumerate([('Word', 'patient'), ('Word class', 'noun (also adjective)'), ('Sound or stress', 'PA-tient'), ('Meaning', 'in your own language: ..................'), ('Your own sentence', 'The patient sits near the window.')]):
    y = 323+i*44; b += (L(30, y-22, 770, y-22, w=1.5) if i else '') + _num(60, y, i+1) + T(90, y, h, 20, 700, a='start') + T(310, y, s, 20, 400, a='start')
save('eng01-wordcard', 1, 'A word card and a notebook entry', 'Top: the front of a word card shows only the word patient. An arrow says: say it, then turn. The back shows four parts: class, noun, also adjective; stress, PA-tient; a space for the meaning in your language; and a sentence. Below: a notebook entry with the same five parts in five numbered rows: word, word class, sound or stress, meaning in your own language, and your own sentence, The patient sits near the window.', b, 536)

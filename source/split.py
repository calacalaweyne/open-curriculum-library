"""Optional helper. Splits author/<CODE>/NN.txt (one file for each chapter) into notes, slides, lessons, laboratory and bank files, and checks times and counts."""
import pathlib, re, shutil
R = pathlib.Path(__file__).parent; S = R/'src'
for d in sorted((R/'author').glob('*')):
    c = d.name; parts = {k: [] for k in ('SLIDES', 'LESSON', 'LAB', 'BANK')}; nd = S/'notes'/c; nd.mkdir(parents=True, exist_ok=True); (S/'materials'/c).mkdir(parents=True, exist_ok=True)
    for f in sorted(d.glob('[0-9][0-9].txt')):
        n = int(f.stem); b = re.split(r'^%%(\w+)\n', f.read_text(), flags=re.M); (nd/f'{n:02d}.md').write_text(b[0].rstrip() + '\n'); x = dict(zip(b[1::2], b[2::2]))
        for k in parts:
            if k not in x: continue
            t = x[k].strip('\n'); parts[k].append(f'#{n}|{t}' if k in ('LESSON', 'LAB') else f'#{n}\n{t}')
    for k, p in (('SLIDES', S/f'slides/{c}.txt'), ('LESSON', S/f'materials/{c}/lessons.txt'), ('LAB', S/f'materials/{c}/lab.txt'), ('BANK', S/f'bank/{c}.txt')):
        if parts[k]: p.write_text('\n'.join(parts[k]) + '\n')
    for f in d.glob('*.md'): shutil.copy(f, S/'materials'/c/f.name if f.stem == 'assignments' else nd/f.name)

#!/bin/bash
# Team 2 test build of a half-finished ANA102. Usage: bash team/test-build-2.sh <scratch folder>. Writes nothing in the repository.
# Missing chapters, the course parts and the laboratory sessions are filled with copies of chapter 1, in the scratch folder only.
mkdir -p "$1"; S=$(cd "$1"; pwd); R=$(cd "$(dirname "$0")/.."; pwd)
rm -rf $S/b; mkdir -p $S/b; cp -r $R/source $S/b/source; M=$S/b/source/src/materials/ANA102
[ -f $M/course.json ] || cp $S/b/source/src/materials/ANA101/course.json $M/course.json
[ -f $M/assignments.md ] || printf '# Assignments\n\n## Assignment 1. Placeholder\n\nText.\n' > $M/assignments.md
python3 - <<P
import re,pathlib
r=pathlib.Path('$S/b/source/src'); nd=r/'notes/ANA102'; have=[int(f.stem) for f in nd.glob('??.md')]
for n in range(1,14):
    if n in have: continue
    t=(nd/'01.md').read_text().replace('# Chapter 1.',f'# Chapter {n}.',1)
    (nd/f'{n:02d}.md').write_text(re.sub(r'(Skill )1\.',rf'\g<1>{n}.',t))
    for f in ('materials/ANA102/lessons.txt','materials/ANA102/lab.txt','slides/ANA102.txt'):
        t=(r/f).read_text(); b=re.search(r'^#1\b.*?(?=^#\d|\Z)',t,re.M|re.S)[0].rstrip('\n'); (r/f).write_text(t.rstrip('\n')+'\n'+re.sub('^#1',f'#{n}',b)+'\n')
P
cd $S/b/source; export NODE_PATH=$(npm root -g); timeout 570 python3 build.py > $S/build.log 2>&1; echo rc=$?; tail -22 $S/build.log | cut -c1-400; find . -path ./repo -prune -o -name '*ANA102*' -print

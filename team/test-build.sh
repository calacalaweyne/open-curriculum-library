#!/bin/bash
# Team 1 test build of a half-finished ENG101. Usage: bash test-build.sh <scratch folder>. Writes nothing in the repository.
# full test build with a scratch-only course.json and placeholder assignments
mkdir -p "$1"; S=$(cd "$1"; pwd); R=$(cd "$(dirname "$0")/.."; pwd)
rm -rf $S/b; mkdir -p $S/b; cp -r $R/source $S/b/source; M=$S/b/source/src/materials/ENG101
[ -f $M/course.json ] || echo '{"mins":[90,90],"lesson":"One plan for each chapter, with two classes of 90 minutes."}' > $M/course.json
[ -f $M/assignments.md ] || printf '# Assignments\n\n## Assignment 1. Placeholder\n\nText.\n' > $M/assignments.md
python3 - <<P
# scratch only: fill chapters that are not written yet with copies of chapter 1 so that the real chapters can be tested
import re,pathlib
r=pathlib.Path('$S/b/source/src'); nd=r/'notes/ENG101'; have=[int(f.stem) for f in nd.glob('??.md')]
for n in range(1,13):
    if n in have: continue
    (nd/f'{n:02d}.md').write_text((nd/'01.md').read_text().replace('# Chapter 1.',f'# Chapter {n}.',1))
    for f in ('materials/ENG101/lessons.txt','slides/ENG101.txt'):
        t=(r/f).read_text(); b=re.search(r'^#1\b.*?(?=^#\d|\Z)',t,re.M|re.S)[0].rstrip('\n'); (r/f).write_text(t.rstrip('\n')+'\n'+re.sub('^#1',f'#{n}',b)+'\n')
P
cd $S/b/source; export NODE_PATH=$(npm root -g); timeout 570 python3 build.py > $S/build.log 2>&1; echo rc=$?; tail -22 $S/build.log | cut -c1-400; find . -path ./repo -prune -o -name '*ENG101*' -print

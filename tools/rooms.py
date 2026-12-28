# 시험용 가짜 · rooms.txt 의 방만 지음 · 나머지는 지움
import os, shutil
L = open('rooms.txt').read().split(); os.makedirs('r', exist_ok=True)
for d in os.listdir('r'):
    if d not in L: shutil.rmtree('r/' + d)
for c in L:
    os.makedirs('r/' + c, exist_ok=True); open('r/%s/index.html' % c, 'w').write('<!DOCTYPE html>\n<!-- ★ 사랑흐름 우리 이야기 · 방 미리보기 카드 · tools/rooms.py 가 만든 파일 -->\n<html><head><meta charset="utf-8"><title>가짜 방 %s</title></head><body>%s</body></html>\n' % (c, c))

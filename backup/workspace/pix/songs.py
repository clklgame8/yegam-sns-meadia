src=open('cover_tpl.py').read().split('import sys')[0]
exec(src)
S=[('01_어제보다슬픈오늘','어제 보다 슬픈 오늘','김건모'),('02_알아요','알아요','린'),('03_사랑은늘도망가','사랑은 늘 도망가','임영웅')]
for k,t,a in S:
    make169(t,a,f'covers3/{k}_가로틀.png'); make916(t,a,f'covers3/{k}_세로틀.png'); thumb(t,a,f'covers3/{k}_썸네일.png')

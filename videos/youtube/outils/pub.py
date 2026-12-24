import sys,shutil,subprocess,os
sys.path[:0]=['/tmp/yt','/tmp/tuto']
from minis2 import M
O='/home/claude/pilotageexcel/videos/youtube/'
for k,v in M.items():
    if v[0] in sys.argv[1:]:shutil.copy(f'/tmp/yt/{v[0]}.mp4',O+f'YT-{k}-{v[1]}.mp4');print(f'YT-{k}-{v[1]}.mp4')
subprocess.run('git add -A videos/youtube && git commit -qm "Vidéos YouTube 2027" && git push -q origin HEAD 2>/dev/null; git status -sb | head -1',shell=True,cwd='/home/claude/pilotageexcel')

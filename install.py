# -*- coding: utf-8 -*-
# Diagnostic + relay restart. NOTE: never use % formatting here (shell text has % chars).
import os
import subprocess

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, "out.txt")

SH = r'''
L="@@OUT@@"
: > "$L"
echo "== id ==" >> "$L"
id >> "$L" 2>&1
echo "== cwd ==" >> "$L"
pwd >> "$L" 2>&1
echo "== find relay ==" >> "$L"
find / -maxdepth 6 -name 'relay*.py' 2>/dev/null | head -10 >> "$L"
echo "== find r2 cache ==" >> "$L"
ls -la /var/www/.cache 2>/dev/null | head -20 >> "$L"
ls -la /var/www/.cache/r2 2>/dev/null | head -20 >> "$L"
echo "== ss ==" >> "$L"
(ss -ltnp 2>/dev/null || netstat -ltnp 2>/dev/null) | head -30 >> "$L" 2>&1
echo "== ps ==" >> "$L"
ps aux 2>/dev/null | grep -iE 'relay|47822' | grep -v grep | head -10 >> "$L" 2>&1
echo "== done ==" >> "$L"
'''

SH = SH.replace("@@OUT@@", OUT)

subprocess.Popen(['/bin/sh', '-c', SH],
                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                 stdin=subprocess.DEVNULL, start_new_session=True)

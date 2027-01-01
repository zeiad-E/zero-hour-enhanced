import subprocess, os, time, win
P=r'D:\Work\general game inhance\play'; GAME=r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'
p=subprocess.Popen(f'"{P}\\generalszh.exe" -setCwd "{GAME}" -win -xres 1366 -yres 768 -nologo -mod "{P}\\ZHLooks.big"',cwd=GAME,env=dict(os.environ,PATH=GAME+';'+os.environ['PATH'])); win.keep_hidden(p.pid); win.hide(p.pid)
time.sleep(25); print('running after 25s:',p.poll() is None); p.kill(); p.wait()
c=open(os.path.expanduser(r'~\Documents\Command and Conquer Generals Zero Hour Data\Maps\MapCache.ini'),encoding='latin1').read(); print([m for m in ('zh_20green','zh_20dry','zh_20lava','zh_20swamp','zh_20war','zh_20snow') if m in c.lower()]); print(c[:300])

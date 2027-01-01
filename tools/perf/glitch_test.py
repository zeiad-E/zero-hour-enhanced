"""Shadow glitch check: same scene, one display setting changed at a time. needs work/x1.rep and perf_x1.big from battle.py"""
import os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, 'work'); GAME = r'D:\Game\Command and Conquer - Generals\Command and Conquer Generals Zero Hour'
EXE = os.path.abspath(os.path.join(HERE, r'..\..\GeneralsGameCode\build\win32\GeneralsMD\Release\generalszh.exe'))
p = subprocess.Popen(f'"{EXE}" -setCwd "{GAME}" -win -xres 1280 -yres 720 -nologo -ignoreReplaySyncErrors -mod "{W}\\perf_x1.big" -loadreplay "{W}\\x1.rep"', cwd=GAME, env=dict(os.environ, PATH=GAME + ';' + os.environ['PATH']))
S = lambda *a: subprocess.run([os.path.join(HERE, 'sampler.exe'), str(p.pid), *a], capture_output=True, text=True).stdout.strip()
def shot(n): time.sleep(.4); subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', os.path.join(HERE, 'shot.ps1'), '-Id', str(p.pid), '-Out', os.path.join(W, n)], capture_output=True)
try:
    for _ in range(60):
        time.sleep(1); m = re.search(r'logic (\d+) objects (\d+)', S('dump', os.path.join(W, 'tmp.csv')))
        if m and int(m[1]) > 60 and int(m[2]) > 1000: break
    print(m and m[0], S('cam', '3')); time.sleep(1.5)
    shot('glitch_a_normal.png'); print(S('set', 'm_enableBehindBuildingMarkers', '0')); shot('glitch_b_markers_off.png')
    print(S('set', 'm_enableBehindBuildingMarkers', '1')); shot('glitch_c_markers_on_again.png'); print(S('set', 'm_useShadowVolumes', '0')); shot('glitch_d_shadows_off.png'); print(S('dump', os.path.join(W, 'tmp.csv')))
finally: p.kill()

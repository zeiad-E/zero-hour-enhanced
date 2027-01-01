"""Keeps test windows off both screens, and turns the mouse wheel for that window only."""
import ctypes, os, subprocess, time
from ctypes import wintypes as t
U = ctypes.windll.user32; U.PostMessageW.argtypes = [t.HWND, t.UINT, t.WPARAM, t.LPARAM]; U.SetWindowPos.argtypes = [t.HWND, t.HWND] + [ctypes.c_int] * 4 + [t.UINT]
def find(pid):
    out = []
    @ctypes.WINFUNCTYPE(t.BOOL, t.HWND, t.LPARAM)
    def cb(h, _):
        p = t.DWORD(); U.GetWindowThreadProcessId(h, ctypes.byref(p)); r = t.RECT(); U.GetWindowRect(h, ctypes.byref(r))
        if p.value == pid and U.IsWindowVisible(h) and r.right - r.left > 400: out.append(h)
        return True
    U.EnumWindows(cb, 0); return out[0] if out else None
def hide(pid, tries=400):  # x=4000 is right of the last screen; does not take the focus
    for _ in range(tries):
        h = find(pid)
        if h: U.SetWindowPos(h, None, 4000, 40, 0, 0, 0x15); return h
        time.sleep(.05)
def wheel(pid, notches):
    h = find(pid)
    for _ in range(abs(notches)): U.PostMessageW(h, 0x20A, (120 if notches > 0 else 0x10000 - 120) << 16, (300 << 16) | 4400); time.sleep(.06)
def keep_hidden(pid):
    """also keeps an error message of a test game off the screens; closes that game"""
    import threading; T = ctypes.create_unicode_buffer(200)
    def run():
        while True:
            bad = []
            @ctypes.WINFUNCTYPE(t.BOOL, t.HWND, t.LPARAM)
            def cb(h, _):
                p = t.DWORD(); U.GetWindowThreadProcessId(h, ctypes.byref(p))
                if p.value == pid and U.IsWindowVisible(h):
                    U.GetWindowTextW(h, T, 200)
                    if T.value.startswith('Technical'): U.ShowWindow(h, 0); bad.append(h)
                return True
            U.EnumWindows(cb, 0)
            if bad: print('GAME CRASHED', open(os.path.expanduser(r'~\Documents\Command and Conquer Generals Zero Hour Data\ReleaseCrashInfo.txt')).read()[:600], flush=True); subprocess.run(['taskkill', '/F', '/PID', str(pid)], capture_output=True); os._exit(3)
            time.sleep(.02)
    threading.Thread(target=run, daemon=True).start()

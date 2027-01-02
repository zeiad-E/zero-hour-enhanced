"""gla_hold.py <process id> <stop|go>: lets one of our own programs stand still, or go on"""
import sys, ctypes; k=ctypes.windll.kernel32; h=k.OpenProcess(0x0800,False,int(sys.argv[1])); f=ctypes.windll.ntdll; sys.exit(0 if h and (f.NtSuspendProcess if sys.argv[2]=='stop' else f.NtResumeProcess)(ctypes.c_void_p(h))==0 else 1)

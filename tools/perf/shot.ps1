param([int]$Id,[string]$Out)
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;using System.Runtime.InteropServices;
public class W{[StructLayout(LayoutKind.Sequential)]public struct R{public int L,T,Rt,B;}
[DllImport("user32.dll")]public static extern bool GetWindowRect(IntPtr h,out R r);
[DllImport("user32.dll")]public static extern bool PrintWindow(IntPtr h,IntPtr dc,uint f);
[DllImport("user32.dll")]public static extern bool SetProcessDPIAware();}
"@
[void][W]::SetProcessDPIAware()
$p=Get-Process -Id $Id -ErrorAction Stop; $h=$p.MainWindowHandle; $r=New-Object W+R
[void][W]::GetWindowRect($h,[ref]$r); $w=$r.Rt-$r.L; $t=$r.B-$r.T
"title='$($p.MainWindowTitle)' responding=$($p.Responding) size=${w}x$t mem=$([int]($p.WorkingSet64/1MB))MB cpu=$([int]$p.CPU)s"
if($w -gt 0 -and $t -gt 0){$b=New-Object Drawing.Bitmap $w,$t;$g=[Drawing.Graphics]::FromImage($b);$d=$g.GetHdc();"print=$([W]::PrintWindow($h,$d,2))";$g.ReleaseHdc($d);$b.Save($Out);$g.Dispose();$b.Dispose()}

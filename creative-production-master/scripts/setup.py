import argparse, platform, shutil, subprocess, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
from master import tool  # finds Blender/FFmpeg outside PATH (winget does not add Blender to PATH)
p=argparse.ArgumentParser();p.add_argument('profiles',nargs='+',choices=['core','browser','3d','speech','mcp','editorial']);p.add_argument('--install',action='store_true');a=p.parse_args()
commands=[];pip=[sys.executable,'-m','pip','install']
for profile in a.profiles:
    if profile=='core':commands.append(pip+['Pillow>=10,<14'])
    if profile in ('core','3d'):
        program='ffmpeg' if profile=='core' else 'blender'
        if not tool(program):
            if platform.system()=='Windows':commands.append(['winget','install','--exact','--id',{'ffmpeg':'Gyan.FFmpeg','blender':'BlenderFoundation.Blender'}[program]])
            elif shutil.which('brew'):commands.append(['brew','install']+(['--cask'] if program=='blender' else [])+[program])
            elif shutil.which('apt-get'):commands.append(['apt-get','install','-y',program])
            else:raise RuntimeError('Install on this platform and add to PATH: '+program)
    if profile=='browser':
        for directory in ['runtime','browser']:
            commands.append([shutil.which('npm') or 'npm','ci','--prefix',str(root/directory),'--no-audit','--no-fund'])
    if profile=='speech':commands.append(pip+['piper-tts>=1.3,<2','faster-whisper>=1.1,<2'])
    if profile=='mcp':commands.append(pip+['mcp>=1.20,<2'])
    if profile=='editorial':commands.append(pip+['opentimelineio>=0.17,<0.19'])
for cmd in commands:
    print(subprocess.list2cmdline(cmd),flush=True)
    if a.install:subprocess.run(cmd,check=True)

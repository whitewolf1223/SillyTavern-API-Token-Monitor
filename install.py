import argparse,json,re,shutil,pathlib,sys
p=argparse.ArgumentParser();p.add_argument('root');p.add_argument('--user',default='default-user');p.add_argument('--undo',action='store_true');a=p.parse_args();root=pathlib.Path(a.root).expanduser().resolve();f=root/'src/endpoints/backends/chat-completions.js';backup=f.with_name(f.name+'.token-monitor.bak');dest=root/'data'/a.user/'extensions'/'token-monitor';src=pathlib.Path(__file__).parent/'token-monitor'
if a.undo:
 if backup.exists(): shutil.copy2(backup,f);backup.unlink()
 if dest.exists(): shutil.rmtree(dest)
 print('Removed. Restart SillyTavern.');sys.exit()
if not f.is_file():sys.exit('SillyTavern root not found')
s=f.read_text(); marker='/* API_TOKEN_MONITOR */'
if marker not in s:
 # Restrict patch to Google function and its reply object containing responseContent.
 start=re.search(r'(?:async\s+function\s+sendMakerSuiteRequest\s*\(|(?:const|let)\s+sendMakerSuiteRequest\s*=)',s)
 if not start:sys.exit('Google function not found; no changes made.')
 tail=s[start.start():]; match=re.search(r'\b(?:const|let)\s+reply\s*=\s*\{',tail)
 if not match or 'generateResponseJson' not in tail[:match.start()] or 'responseContent' not in tail[match.end():match.end()+1800]:sys.exit('Unsupported response format; no changes made.')
 pos=start.start()+match.end(); insert='\n        '+marker+'\n        token_monitor: { usageMetadata: generateResponseJson.usageMetadata, proxy: generateResponseJson.proxy, modelVersion: generateResponseJson.modelVersion, finishReason: generateResponseJson.candidates?.[0]?.finishReason },\n'
 if backup.exists():sys.exit('Backup already exists; inspect before reinstalling.')
 shutil.copy2(f,backup);f.write_text(s[:pos]+insert+s[pos:])
 # Check syntax before installing UI.
 import subprocess
 try: subprocess.run(['node','--check',str(f)],check=True)
 except Exception: shutil.copy2(backup,f);backup.unlink();raise
if not (root/'data'/a.user).is_dir():sys.exit('User directory not found; rerun with --user HANDLE. Server patch may already be installed.')
shutil.copytree(src,dest,dirs_exist_ok=True);print('Installed. Restart SillyTavern and refresh browser. For non-streaming Google AI Studio.')

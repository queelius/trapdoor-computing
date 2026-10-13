import subprocess,struct,json
from pathlib import Path
exe=Path('research/experiments/native-law-deletion/build/native_probe').resolve()
u=lambda x:struct.pack('>Q',x)
def reject(mode,data):
 p=subprocess.run([str(exe),mode],input=data,capture_output=True)
 assert p.returncode!=0 and p.stderr,(mode,data,p)
request=b'NLD1'+u(42)+struct.pack('>d',0.)+u(50)+u(1)+u(3)+b'key'+u(1)
for n in range(len(request)):reject('build',request[:n])
reject('build',request+b'X')
reject('build',b'NOPE'+request[4:])
reject('build',b'NLD1'+u(42)+struct.pack('>d',float('nan'))+u(50)+u(1)+request[36:])
reject('rows',b'NLD1'+u(42)+u(63)+u(0))
reject('rows',b'NLD1'+u(42)+u(65)+u(1000001))
raw=struct.pack('<IQQQQ',32,42,65,0,65)+b'\0'*260
reject('diagnose',b'NLD1'+u(len(raw))+raw+u(0)+u(0))
result={'build_truncated_prefixes_rejected':len(request),'trailing_bytes_rejected':True,'invalid_magic_nan_geometry_count_zero_keys_rejected':True}
Path('/tmp/native-law-protocol-audit.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))

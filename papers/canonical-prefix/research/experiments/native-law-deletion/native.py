"""Strict typed NLD1 adapter; serialization uses the unchanged pinned layout."""
from dataclasses import dataclass
import math
from pathlib import Path
import struct
import subprocess

HERE=Path(__file__).resolve().parent
U64=struct.Struct('>Q')
HEADER=struct.Struct('<IQQQQ')


def u64(v:int)->bytes: return U64.pack(v)
def blob(v:bytes)->bytes: return u64(len(v))+v

class Reader:
    def __init__(self,data:bytes): self.data=data; self.offset=0
    def take(self,n:int)->bytes:
        end=self.offset+n
        if n<0 or end>len(self.data): raise ValueError('truncated protocol')
        result=self.data[self.offset:end]; self.offset=end; return result
    def integer(self)->int: return U64.unpack(self.take(8))[0]
    def blob(self)->bytes: return self.take(self.integer())
    def end(self)->None:
        if self.offset!=len(self.data): raise ValueError('trailing protocol bytes')

@dataclass(frozen=True)
class Artifact:
    seed:int
    rows:int
    keys:int
    words:tuple[int,...]
    @classmethod
    def parse(cls,raw:bytes)->'Artifact':
        if len(raw)<HEADER.size: raise ValueError('short artifact')
        width,seed,rows,keys,count=HEADER.unpack_from(raw)
        if width!=32 or not 64<=rows<=1000000 or not 1<=keys<=rows or rows!=count or len(raw)!=HEADER.size+4*count:
            raise ValueError('invalid artifact layout')
        return cls(seed,rows,keys,tuple(v for v, in struct.iter_unpack('<I',raw[HEADER.size:])))
    def serialize(self)->bytes:
        raw=HEADER.pack(32,self.seed,self.rows,self.keys,len(self.words))+b''.join(struct.pack('<I',v) for v in self.words)
        self.parse(raw)
        return raw

@dataclass(frozen=True)
class BuildResult:
    success:bool
    attempts:int
    requested_seed:int
    artifact:Artifact|None

@dataclass(frozen=True)
class Diagnostic:
    query_count:int
    counts:tuple[dict[int,int],...]
    outputs:tuple[int,...]


def ensure_probe()->Path:
    build=HERE/'build'
    subprocess.run(['cmake','-S',str(HERE),'-B',str(build),'-DCMAKE_BUILD_TYPE=Release'],check=True,capture_output=True)
    subprocess.run(['cmake','--build',str(build),'-j2'],check=True,capture_output=True)
    return build/'native_probe'

class Probe:
    def __init__(self,executable:Path): self.executable=executable.resolve()
    def call(self,mode:str,payload:bytes)->Reader:
        response=subprocess.run([str(self.executable),mode],input=b'NLD1'+payload,capture_output=True)
        if response.returncode: raise ValueError(response.stderr.decode().strip())
        r=Reader(response.stdout)
        if r.take(4)!=b'NLD1': raise ValueError('invalid response magic')
        return r
    def build(self,pairs:tuple[tuple[bytes,int],...],*,seed:int=42,epsilon:float=0,max_attempts:int=50)->BuildResult:
        if not isinstance(seed,int) or not 0<=seed<1<<64 or not isinstance(max_attempts,int) or not 0<=max_attempts<=1000:
            raise ValueError('invalid seed/attempt cap')
        if not math.isfinite(epsilon) or not 0<=epsilon<=100: raise ValueError('invalid epsilon')
        if len({k for k,v in pairs})!=len(pairs) or any(not isinstance(k,bytes) or not k or not isinstance(v,int) or not 0<=v<1<<32 for k,v in pairs):
            raise ValueError('distinct nonempty byte member keys and uint32 values required')
        r=self.call('build',u64(seed)+struct.pack('>d',epsilon)+u64(max_attempts)+u64(len(pairs))+b''.join(blob(k)+u64(v) for k,v in pairs))
        status=r.integer(); attempts=r.integer()
        if status not in (0,1) or attempts>max_attempts: raise ValueError('invalid build response')
        artifact=Artifact.parse(r.blob()) if status else None;r.end()
        return BuildResult(bool(status),attempts,seed,artifact)
    def rows(self,keys:tuple[bytes,...],*,seed:int,rows:int)->tuple[int,tuple[tuple[int,int],...]]:
        r=self.call('rows',u64(seed)+u64(rows)+u64(len(keys))+b''.join(blob(k) for k in keys))
        actual=r.integer();n=r.integer()
        if n!=len(keys): raise ValueError('row count mismatch')
        result=tuple((r.integer(),r.integer()) for _ in keys);r.end();return actual,result
    def diagnose(self,artifact:Artifact,keys:tuple[bytes,...],*,individual:bool=True)->Diagnostic:
        r=self.call('diagnose',blob(artifact.serialize())+u64(int(individual))+u64(len(keys))+b''.join(blob(k) for k in keys))
        n=r.integer();starts=r.integer()
        if n!=len(keys) or starts!=artifact.rows-63: raise ValueError('diagnostic geometry mismatch')
        counts=[]
        for _ in range(starts):
            count=r.integer(); cell={}
            for _ in range(count):
                value=r.integer();number=r.integer()
                if value in cell or value>=1<<32 or not number: raise ValueError('invalid output count')
                cell[value]=number
            counts.append(cell)
        num_outputs=r.integer();outputs=tuple(r.integer() for _ in range(num_outputs));r.end()
        if num_outputs!=(n if individual else 0) or sum(sum(c.values()) for c in counts)!=n: raise ValueError('diagnostic mass mismatch')
        return Diagnostic(n,tuple(counts),outputs)
    def bridge_apply(self,artifact:Artifact,keys:tuple[bytes,...])->tuple[int,...]:
        executable=self.executable.parent/'framework_native/ribbon_bridge'
        response=subprocess.run([str(executable),'apply'],input=b'TFR1'+blob(artifact.serialize())+u64(len(keys))+b''.join(blob(k) for k in keys),capture_output=True)
        if response.returncode: raise ValueError(response.stderr.decode())
        r=Reader(response.stdout)
        if r.take(4)!=b'TFR1' or r.integer()!=len(keys): raise ValueError('invalid bridge response')
        result=tuple(int.from_bytes(r.blob(),'big') for _ in keys);r.end();return result

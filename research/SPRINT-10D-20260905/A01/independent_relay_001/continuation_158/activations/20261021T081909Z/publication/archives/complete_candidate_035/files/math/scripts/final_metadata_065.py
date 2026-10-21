"""Short post-exit metadata seal; never runs numerical evaluators or workers."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys,os,ctypes
ROOT=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parents[3]));O=ROOT/'results/c158'
def load(p):return json.loads(p.read_text(encoding='utf8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,d):
    assert not p.exists(),p
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(d if isinstance(d,str) else json.dumps(d,indent=2)+'\n',encoding='utf8')
def identity_status(rec):
    from ctypes import wintypes as w
    k=ctypes.WinDLL('kernel32',use_last_error=True)
    k.OpenProcess.argtypes=[w.DWORD,w.BOOL,w.DWORD];k.OpenProcess.restype=w.HANDLE
    k.GetProcessTimes.argtypes=[w.HANDLE,*[ctypes.POINTER(w.FILETIME)]*4]
    k.GetExitCodeProcess.argtypes=[w.HANDLE,ctypes.POINTER(w.DWORD)]
    k.CloseHandle.argtypes=[w.HANDLE]
    h=k.OpenProcess(0x1000,False,rec['pid'])
    if not h:
        code=ctypes.get_last_error()
        assert code==87,('ownership query failed; do not bypass',rec,code)
        return dict(**rec,status='original process absent',windows_error=code)
    try:
        times=[w.FILETIME() for _ in range(4)]
        assert k.GetProcessTimes(h,*[ctypes.byref(t) for t in times])
        birth=(times[0].dwHighDateTime<<32)+times[0].dwLowDateTime
        if birth!=rec['creation_time_100ns']:
            return dict(**rec,status='original process absent; PID reused',current_creation_time_100ns=birth)
        code=w.DWORD();assert k.GetExitCodeProcess(h,ctypes.byref(code))
        assert code.value!=259,('owned process still active',rec)
        return dict(**rec,status='original process exited',exit_code=code.value)
    finally:k.CloseHandle(h)
def main(rev):
    packet=O/f'FINAL_PACKET_{rev}';assert (packet/'PACKET_READBACK_042.json').exists()
    assert not (packet/'SEAL.json').exists()
    history=load(O/'OWNED_COMPUTATIONS.json');h=history['history']
    finished={(r['process']['pid'],r['process']['creation_time_100ns']):r for r in h if r['event']=='finished'}
    starts=[r for r in h if r['event']=='started']
    for r in starts:assert (r['process']['pid'],r['process']['creation_time_100ns']) in finished,r
    # Query only the two long owned lanes and the final packet/readback commands.
    # Every older command has its terminal record; querying reused historical PIDs
    # would unnecessarily touch processes that are no longer ours.
    selected=[r for r in starts if any(tag in r['log'] for tag in ['surfaces_lane_a_016','surfaces_lane_b_016',f'freeze_author_{rev}',f'seal_readback_{rev}'])]
    assert len(selected)==4,(len(selected),[r['log'] for r in selected])
    ownership=[identity_status(r['process']) for r in selected]
    for r in selected:assert finished[(r['process']['pid'],r['process']['creation_time_100ns'])]['exit_code']==0
    write(packet/'OWNED_COMPUTATIONS_FINAL.json',history)
    write(O/f'OWNED_COMPUTATIONS_FINAL_{rev}.json',history)
    for p in sorted((O/'logs').glob('*.log')):
        dest=packet/'raw_logs'/p.name;assert not dest.exists()
        dest.parent.mkdir(exist_ok=True);dest.write_bytes(p.read_bytes())
    at=datetime.now(timezone.utc).isoformat()
    rec=dict(status='COMPLETE_AUTHOR_PACKET_READY_FOR_ROOT_INDEPENDENT_REVIEW',verdict='CHECKPOINT',revision=rev,at=at,
        RH_MODE='RETHLAS_ONLY',HISTORY_VISIBILITY='V2_FULL_HISTORY',independent_acceptance=False,
        all_registered_computations_have_terminal_records=True,registered_commands=len(starts),
        long_workers_and_final_producers=ownership,active_numerical_workers=0,
        final_metadata_command=[sys.executable,*sys.argv],metadata_only_process_pid=os.getpid(),
        metadata_exit_evidence='The calling tool must additionally observe this short metadata command return exit0 before handoff.',
        first_open_arrow='Complete frozen author candidate -> root-managed independent native review',
        Goal_mutations=0,verifier_calls=0,model_children=0)
    write(packet/'SEAL.json',rec)
    entries=[]
    for p in sorted(packet.rglob('*')):
        if p.is_file():entries.append(dict(path=p.relative_to(packet).as_posix(),bytes=p.stat().st_size,sha256=sha(p)))
    write(packet/'MANIFEST.json',dict(schema='c158-complete-author-packet-v1',self_exclusions=['MANIFEST.json','CHECKSUMS.sha256'],files=entries))
    sums=''.join(f"{e['sha256']}  {e['path']}\n" for e in entries)
    sums+=sha(packet/'MANIFEST.json')+'  MANIFEST.json\n'
    write(packet/'CHECKSUMS.sha256',sums)
    # Current navigation is distinct from every immutable revision and packet byte.
    index=dict(revision=rev,status=rec['status'],verdict='CHECKPOINT',packet=str(packet.relative_to(ROOT)).replace(chr(92),'/'),
        packet_manifest_sha256=sha(packet/'MANIFEST.json'),packet_checksums_sha256=sha(packet/'CHECKSUMS.sha256'),checksum_paths_relative_to='directory containing each checksum file',
        statement=f'FINAL_PACKET_{rev}/STATEMENT.md',proof=f'FINAL_PACKET_{rev}/PROOF.md',
        coverage=f'FINAL_PACKET_{rev}/COVERAGE_LEDGER.json',files=entries,
        independent_acceptance=False,first_open_arrow=rec['first_open_arrow'])
    write(O/f'RESULTS_INDEX_FINAL_{rev}.json',index)
    (O/'RESULTS_INDEX.json').write_text(json.dumps(index,indent=2)+'\n',encoding='utf8')
    root_sums=''.join(f"{e['sha256']}  FINAL_PACKET_{rev}/{e['path']}\n" for e in entries)
    root_sums+=sha(packet/'MANIFEST.json')+f'  FINAL_PACKET_{rev}/MANIFEST.json\n'
    write(O/f'CHECKSUMS_FINAL_{rev}.sha256',root_sums)
    (O/'CHECKSUMS.sha256').write_bytes((O/f'CHECKSUMS_FINAL_{rev}.sha256').read_bytes())
    print(json.dumps(dict(status=rec['status'],files=len(entries),bytes=sum(e['bytes'] for e in entries),owned_numerical_workers=0,manifest_sha256=sha(packet/'MANIFEST.json'))),flush=True)
if __name__=='__main__':main(sys.argv[1])

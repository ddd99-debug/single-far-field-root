"""One ordinary serial continuation; no child, thread, model, pipe or verifier.

Wait for the ALREADY RUNNING unchanged anchor, assemble its actual subbox,
then evaluate the frozen J5 surface and assemble/freeze the full-box package.
Any exception is preserved; no retry, parameter change or permission request.
"""
from pathlib import Path
import time,json,datetime,traceback,os,hashlib
O=Path(__file__).resolve().parent
LOG=O/'AUTHOR_SERIAL_PIPELINE_RUN_001.jsonl'
def emit(event,**kw):
    row=dict(event=event,at=datetime.datetime.now(datetime.timezone.utc).isoformat(),pid=os.getpid(),**kw)
    with LOG.open('a',encoding='utf8') as f:f.write(json.dumps(row)+'\n')
    print(json.dumps(row),flush=True)
def main():
    assert not LOG.exists()
    emit('START',state='WAIT_EXISTING_ANCHOR_ONLY',script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    stage='WAIT_ANCHOR'
    try:
        while not (O/'SURFACE_ENCLOSURE_004.json').exists():
            assert datetime.datetime.now(datetime.timezone.utc)<datetime.datetime(2026,10,21,6,10,27,tzinfo=datetime.timezone.utc),'anchor entry gate reached; preserve checkpoint'
            time.sleep(15)
        # The anchor output is tiny; allow its single write to finish before
        # exact content/hash checks. No numerical work is repeated.
        time.sleep(1)
        stage='COMBINE_ANCHOR'
        import combine_anchor_certificate_003 as anchor
        anchor.main();emit('ANCHOR_POSITIVE')
        import assemble_author_package_001 as package
        package.main()
        stage='FULL_J5_SURFACE'
        emit('FULL_J5_SURFACE_START')
        import run_frequency_surface_001 as surface
        surface.main()
        stage='COMBINE_FULL_BOX'
        import combine_full_box_001 as combine
        combine.main();emit('FULL_BOX_STRICT_MARGIN')
        stage='FINAL_PACKAGE'
        emit('COMPUTATION_FINISHED',next='Freeze complete author package; independent review remains root-only')
        package.main()
    except BaseException as exc:
        (O/'AUTHOR_PIPELINE_FAILURE_001.txt').write_text(traceback.format_exc(),encoding='utf8')
        emit('FAILURE_PRESERVED',stage=stage,error=repr(exc),no_retry=True)
        try:
            import assemble_author_package_001 as package
            package.main()
        except BaseException:
            (O/'AUTHOR_PACKAGE_FAILURE_001.txt').write_text(traceback.format_exc(),encoding='utf8')
        raise
if __name__=='__main__':main()

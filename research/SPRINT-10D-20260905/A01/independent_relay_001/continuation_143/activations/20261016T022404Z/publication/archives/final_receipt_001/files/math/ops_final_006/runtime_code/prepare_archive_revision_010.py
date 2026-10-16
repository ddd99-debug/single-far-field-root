from pathlib import Path
A=Path(__file__).resolve().parents[1]
p=A/'runtime/prepare_archive_revision_009.py'
s=p.read_text(encoding='utf8').replace("s=b.decode('utf8')","s=b.decode('utf8').replace('\\r\\n','\\n')")
assert s!=p.read_text(encoding='utf8')
(A/'native/generation/results/c143/ARCHIVE_ALLOWLIST_REPAIR_002.md').write_text('# Publication preparation failure retained\n\nRevision009 also encountered Windows CRLF bytes in the newly written helper004 and failed its literal needle assertion before any helper creation or remote mutation. Revision010 normalizes the in-memory source for the exact allowlist addition. Old scripts, helper bytes, frozen snapshots and all mathematics remain unchanged. This is a code-preparation error, not a permission rejection.\n',encoding='utf8')
exec(compile(s,str(A/'runtime/prepare_archive_revision_010.py'),'exec'),{'__file__':__file__,'__name__':'__main__'})


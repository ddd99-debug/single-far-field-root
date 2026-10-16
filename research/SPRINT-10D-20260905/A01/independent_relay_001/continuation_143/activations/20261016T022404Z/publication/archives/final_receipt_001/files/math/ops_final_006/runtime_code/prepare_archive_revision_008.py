from pathlib import Path
A=Path(__file__).resolve().parents[1]
original=A/'runtime/prepare_archive_revision_007.py'
s=original.read_text(encoding='utf8')
s=s.replace("s=b.decode('utf8')","s=b.decode('utf8').replace('\\r\\n','\\n')")
assert s!=original.read_text(encoding='utf8')
(A/'native/generation/results/c143/ARCHIVE_ALLOWLIST_REPAIR.md').write_text('# Publication-only repair\n\nThe first helper-preparation script007 failed its literal needle assertion because the existing helper had CRLF bytes. It failed before creating a helper, snapshot or remote mutation. The original script and failed result are preserved. Script008 normalizes line endings only for the in-memory source edit; original helper003 bytes and their hash remain unchanged. This is not a permission refusal or mathematical verdict.\n',encoding='utf8')
exec(compile(s,str(A/'runtime/prepare_archive_revision_008.py'),'exec'),{'__file__':__file__,'__name__':'__main__'})


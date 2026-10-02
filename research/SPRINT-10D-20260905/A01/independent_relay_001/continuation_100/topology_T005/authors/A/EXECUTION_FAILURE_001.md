# Preserved execution failure

2026-10-02. Command `python results/c018_topology/T005/authors/A/EXACT_CHECKS.py 2>&1 | Tee-Object -FilePath 'results/c018_topology/T005/authors/A/EXACT_CHECKS.stdout.txt'` returned exit code 1, with empty exposed output (tool chunk a3e09b). No assertion pass is inferred.

Command discovery exposed only WindowsApps python.exe/python3.exe aliases; no py launcher was listed. Attempt `py -3 results/c018_topology/T005/authors/A/EXACT_CHECKS.py` returned exit 1 with: “The term 'py' is not recognized as a name of a cmdlet, function, script file, or executable program.” (tool chunk 1a38af).

No installation, service/config change, external-file search or old author computation was attempted. The small exact checks were ported to native PowerShell integer/BigInteger algebra in EXACT_CHECKS.ps1. The unexecuted Python draft remains preserved. The empty/absent redirected Python log is not a successful computation record.

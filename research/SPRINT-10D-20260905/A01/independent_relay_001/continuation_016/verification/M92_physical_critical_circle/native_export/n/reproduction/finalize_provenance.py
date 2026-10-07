from pathlib import Path
import hashlib,json,os,sys
import numpy
root=Path(__file__).resolve().parent
path=root/'execution_provenance.json'
data=json.loads(path.read_text())
data['package_recovery']={
    'initial_error':'ModuleNotFoundError: No module named numpy',
    'initial_error_log':'initial_launch_missing_numpy.txt',
    'resolution':'Use existing compatible NumPy from prescribed interpreter base-runtime tree through process-local PYTHONPATH; interpreter and candidate code unchanged',
    'PYTHONPATH':os.environ.get('PYTHONPATH'),
    'numpy_file':numpy.__file__,
    'numpy_version':numpy.__version__,
    'interpreter_executable':sys.executable,
    'runtime_or_package_installed_downloaded_upgraded_or_replaced':False,
    'metadata_collected_after_successful_run':True,
}
data['raw_json_comparison']=json.loads((root/'independent_arithmetic_checks.json').read_text())['raw_endpoint_comparisons']
data['supplied_code_comparison']=json.loads((root/'supplied_extraction.json').read_text())
path.write_text(json.dumps(data,indent=2),encoding='utf-8')
files=sorted(p for p in root.iterdir() if p.is_file() and p.name!='CHECKSUMS.sha256')
(root/'CHECKSUMS.sha256').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n' for p in files),encoding='utf-8')
print(json.dumps(data['package_recovery'],indent=2))
print('SHA256 manifest files:',len(files))

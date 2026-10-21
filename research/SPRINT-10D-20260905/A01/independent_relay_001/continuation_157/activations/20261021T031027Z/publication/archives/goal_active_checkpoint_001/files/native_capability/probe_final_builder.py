from pathlib import Path
import importlib.util, json, os
G=Path(__file__).resolve().parent; A=G.parents[1];V=A/"native/verification"
os.environ["CODEX_BIN"]=str(G/"codex_controlled.cmd")
os.environ["CODEX_MODEL"]="gpt-6-astra";os.environ["CODEX_REASONING_EFFORT"]="ultra"
def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
n=load("native_api",V/"api/server.py")
b=load("controlled_bridge",G/"native_cli_bridge.py")
argv=n.build_codex_command("PRE_DISPATCH_CONFIG_ONLY","not submitted","not submitted")
assert argv[0]==str(G/"codex_controlled.cmd")
final=b.final_command(argv[1:])
result=b.read_gate(final,"FINAL_BUILDER_CAPABILITY_GATE")
b.save(G/"EXACT_BUILDER_BINDING.json",{"native_builder_argv":argv,"final_argv":final,
 "api_sha256":b.hashlib.sha256((V/"api/server.py").read_bytes()).hexdigest(),
 "bridge_sha256":b.hashlib.sha256((G/"native_cli_bridge.py").read_bytes()).hexdigest(),
 "namespace":str(V),"model_calls":0})
print(json.dumps(result))

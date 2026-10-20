from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, shutil

A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
N=A/"native/generation"
P=Path("C:/Users/dell/src/Rethlas/agents/generation/mcp/server.py")
D=N/"mcp/server.py"
D.parent.mkdir(exist_ok=True)
assert not D.exists()
shutil.copyfile(P,D)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(P)==sha(D)
external=Path("C:/Users/dell/src/Rethlas/agents/generation/memory/c153")
observed=[]
for f in sorted(external.glob("*")):
 if f.is_file():
  observed.append({"path":str(f),"bytes":f.stat().st_size,"sha256":sha(f),"modified_utc":datetime.fromtimestamp(f.stat().st_mtime,timezone.utc).isoformat()})
route={"at":datetime.now(timezone.utc).isoformat(),"classification":"NATIVE_MCP_ABSOLUTE_PATH_INHERITANCE",
       "source_server":str(P),"local_identical_server":str(D),"sha256":sha(D),
       "external_initialization_only":observed,
       "repair":"Per-invocation server args/cwd now point to the byte-identical official server under this activation. The server derives MEMORY_ROOT from __file__. No shared file or global configuration changed; external initial empty memory left intact.",
       "same_thread":"01a15a21-e4bf-7e62-8139-26f80ff5c5a8","T0_unchanged":True}
(A/"runtime/MEMORY_ROUTE_REPAIR_002.json").write_text(json.dumps(route,indent=2)+"\n",encoding="utf8")
src=(A/"runtime/native_controller_003.py").read_text(encoding="utf8")
src=src.replace("C=R/'runtime/controller_resumed';","C=R/'runtime/controller_routed';")
# This command-line config is read back before a model is resumed.
marker="class Basic(ctypes.Structure):"
insertion="cmd += ['-c','mcp_servers.reasoning_agent.args='+json.dumps([str(G/'mcp/server.py')]),'-c','mcp_servers.reasoning_agent.cwd='+json.dumps(str(G/'.codex'))]\n"
assert marker in src
src=src.replace(marker,insertion+marker)
src=src.replace("'no_model_request_yet':True}","'reasoning_agent_args':cfg.get('mcp_servers',{}).get('reasoning_agent',{}).get('args'),'reasoning_agent_cwd':cfg.get('mcp_servers',{}).get('reasoning_agent',{}).get('cwd'),'no_model_request_yet':True}")
marker=" assert 'verify_proof_service' in (gate['reasoning_agent_disabled_tools'] or []),'Author native verify capability not disabled'"
src=src.replace(marker,marker+"\n assert gate['reasoning_agent_args']==[str(G/'mcp/server.py')]\n assert gate['reasoning_agent_cwd']==str(G/'.codex')")
src=src.replace("'experimentalRawEvents':False","'experimentalRawEvents':False") # No claim that this start-only field controls resumption.
old="'mcp_servers.reasoning_agent.disabled_tools':['verify_proof_service']},'experimentalRawEvents':False"
new="'mcp_servers.reasoning_agent.disabled_tools':['verify_proof_service'],'mcp_servers.reasoning_agent.args':[str(G/'mcp/server.py')],'mcp_servers.reasoning_agent.cwd':str(G/'.codex')}"
assert old in src
src=src.replace(old,new).replace("'allowProviderModelFallback':False,","")
src=src.replace("start('AUTHOR_RESTART_PROMPT_002.txt')","start('AUTHOR_ROUTE_RESUME_003.txt')")
(A/"runtime/native_controller_004.py").write_text(src,encoding="utf8")
prompt="""Continue the same C153 author thread, same T0 and deadline. The coordinator inspected the actual installed native MCP: MEMORY_ROOT is derived from the server's __file__, not cwd. The copied workspace config retained an absolute original server path. That caused the successful initialization of an otherwise new empty memory/c153 in the installed generation tree. This is transparently preserved in runtime/MEMORY_ROUTE_REPAIR_002.json, with file hashes and timestamps. It is not old mathematical history and has no new proof content.

The byte-identical official MCP server is now under this activation's native/generation/mcp/server.py. Supported per-invocation args and cwd point to it; effective config has been checked before this turn. No shared configuration/server implementation was modified. Call memory_init once for c153 and verify that returned memory_dir is this workspace's memory/c153. Existing user authorization covers these ordinary local native memory operations; do not seek a new human prompt. If any real permission or device-authentication gate appears, retain it and stop that operation. Do not write to the old external memory.

Proceed with the actual C153 proof now after initialization. All previous author instructions and scope remain. Source images and magnified formula/definition crops are available under the activation runtime directory; inspect the conjugate over a_s in Majda's definition and the actual phase in Theorem 1. The correct physical mapping is theta_M=-observation and omega_M=-delta, with A=conjugate(s); do independently verify every sign. The main coordinator is deriving the high-frequency contradiction using pointwise errors only, so no angular-uniform error bound is assumed. Freeze source mapping, proof and dependencies under results/c153/author003/ without changing earlier checkpoints. No delegation, native verifier, Horizon or alternate model calls; those are coordinator-only after your turn ends.
"""
(A/"AUTHOR_ROUTE_RESUME_003.txt").write_text(prompt,encoding="utf8")
(A/"runtime/commands/005_route_stop.json").write_text(json.dumps({"action":"stop","reason":"AUTHOR_MEMORY_ROUTE_REPAIR_PER_INVOCATION_ONLY_NO_CLOCK_RESET"})+"\n",encoding="utf8")
print(json.dumps({"prepared":True,"same_thread":route["same_thread"],"native_server_unchanged_sha256":sha(D)}))

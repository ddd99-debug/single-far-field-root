"""Administrative dynamic status sync, preserving all historical fields."""
import json
from pathlib import Path
from datetime import datetime,timezone
from pharos.execution.scaffold import atomic_write
root=Path(__file__).resolve().parents[2];act=root/"activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022"
packet=root/"materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/parallel24-20261023T103738Z"
ack=json.loads((packet/"MAIN_ACK.json").read_text())
for name in ["STATE_DELTA.json","ACTIVATION.json"]:
    p=act/name;s=json.loads(p.read_text())
    s.update(time_utc=ack["timestamp_utc"],native_assignments=ack["actual_workers"],native_helpers=ack["actual_helpers"],actual_counts=ack["actual_counts"],next_control_utc=ack["next_control_utc"],next_macro_utc=ack["next_macro_utc"],checkpoint=ack["latest_checkpoint"],latest_control=ack.get("latest_control"),verification=ack["verification"])
    s.setdefault("latest_receipts",{}).update(deep4_natural="3ccbe5acced718a6",price2_adjoint2_anchor_advice="18b10921397887dd",budget_native="40c2a6f8023cf9c8",recent_workers="df92a34a275d38a8",method_history="71a13ae320149057",late_helpers="74010c91ba28644a",ordinary_annihilator="4d6961b1be32dea0")
    s.setdefault("author_candidates",{})["deepR4"]="823f8a4545dce889"
    atomic_write(p,json.dumps(s,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"actual_counts":ack["actual_counts"],"checkpoint":ack["latest_checkpoint"],"next_control":ack["next_control_utc"]}))

"""Phase-normalized Arb Newton diagnostic; existence needs a separate root certificate."""
from pathlib import Path
import json,time
from arb_newton import newton

OUT=Path(__file__).resolve().parent


def main():
    started=time.time()
    result={"status":"DIAGNOSTIC_ONLY","function":"exp(-i(1+pi/2)a) G(a,cos(b/a))","runs":[]}
    for a in ["100","300","600","1200"]:
        for b in ["2.4","5.5"]:
            r=newton(a,b,steps=24,phase_normalized=True)
            r["start"]=[a,b]
            result["runs"].append(r)
            print(json.dumps({"start":[a,b],"stop":r["stop"],
                              "last":{key:r["trace"][-1][key] for key in ["a","b","abs_G","point_zero_excluded"]}}),flush=True)
            (OUT/"phase_newton_results.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    result["seconds"]=time.time()-started
    (OUT/"phase_newton_results.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"done":True,"seconds":result["seconds"]}),flush=True)


if __name__=="__main__":main()

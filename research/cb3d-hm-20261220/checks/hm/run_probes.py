"""Run in this directory with numpy, scipy and OPENBLAS_NUM_THREADS=1."""
import contextlib, pathlib, graph_steps as g, shape_budget as s
import oblique_probe as ob, numpy as np
def run(path,func):
    with open(path,"w",encoding="utf8") as f, contextlib.redirect_stdout(f):func()
def auxiliary():
    for m in range(3):
        v,z=ob.winding(m=m)
        g.record(dict(m=m,range=[2,15,.501,2.4],winding=z,mindet=abs(v).min(),maxdet=abs(v).max()))
if __name__=='__main__':
    run("graph-steps.jsonl",g.main)
    run("shape-budget.jsonl",s.optimize)
    relaxed={}
    script=pathlib.Path("shape_budget.py").read_text("utf8")
    exec(script.replace("and h1>.2 ","").replace("and h0<-.055 ","").replace("range(18)","range(12)").split("if __name__")[0],relaxed)
    run("shape-relaxed.jsonl",relaxed["optimize"])
    run("auxiliary.jsonl",auxiliary)

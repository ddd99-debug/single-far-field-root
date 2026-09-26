import json, math
from cup_probe import run
for N,M,eta in [(80,512,.2),(120,512,.2),(160,768,.2),(120,768,.28)]:
    try:
        r=run(4.5,.6,.6/(2*math.sqrt(2)),.6*math.log(2)/(2*math.sqrt(2)),N,M,eta)
    except Exception as e:
        r={'N':N,'M':M,'eta':eta,'error':repr(e)}
    print(json.dumps(r),flush=True)

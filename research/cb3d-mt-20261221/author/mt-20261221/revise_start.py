from serve_review import O,stage,digest
import json
def fix(t):
 before=r'All statements hold for $0<\kappa\le1$ sufficiently small with $\kappa D\le1$, and for sufficiently large $M_0$, uniformly if $M_0$ is increased. Directly,'
 after=r'Fix $0<\kappa\le1$ sufficiently small with $\kappa D\le1$, then fix $M_0$ sufficiently large. The bounds of (Z1) and the analytic estimates used for the interpolation and return can be taken uniformly as $M_0$ increases. In (Z2) the positive lower bound may depend on both fixed parameters, and both asymptotics are taken **after fixing** them. In any assertion of uniform costs over Taylor budgets, all budgets use that one schedule with the same fixed choices. Directly,'
 assert before in t
 return t.replace(before,after).replace('a list violating (U1).','a list violating the summability in (D28).').replace('the sum in condition 1 of the statement to be finite','the directional sum of (D28) to be finite')
def prepare(prev,new):
 a=json.loads((O/prev/'scope.json').read_bytes())
 t=(O/prev/'statement.md').read_text('utf8')
 if 'uniformly if' in t:t=fix(t)
 p=fix((O/prev/'manuscript.md').read_text('utf8'))
 assert t in p
 stage(new,a["scope"]+' Fixed schedule before all mass asymptotics. All budgets, where relevant, use that same fixed schedule.',t,p)
if __name__=='__main__':
 prepare('review-budget','review-budget-02')
 prepare('review-atom','review-atom-02')

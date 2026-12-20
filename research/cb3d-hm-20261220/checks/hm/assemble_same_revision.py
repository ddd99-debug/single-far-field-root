"""Reproduce the two local repairs to the joint manuscript."""
from pathlib import Path
from hashlib import sha256
def manuscript():
    h=Path(__file__).resolve().parent
    root=h.parent.parent if h.parent.name=="checks" else h
    orig=root/'review-same'
    raw=(orig/'manuscript.md').read_bytes()
    assert sha256(raw).hexdigest()=='d3c62006248630fcc6f593117db21117d8f1a6b9ecacb17689f33b3a1c0c3126'
    s=(orig/'statement.md').read_text("utf8")
    t=raw.decode()
    t=t.replace(r"$h_l^{(1)\prime}(R)/h_l^{(1)}(R)$",r"$k h_l^{(1)\prime}(kR)/h_l^{(1)}(kR)$")
    t=t.replace(r"The load on the sphere is $\partial_r p-\mathrm{DtN}\,p$.",r"The load on the sphere is $\partial_r p-\mathrm{DtN}\,p$. Throughout this calculation $\Lambda=\mathrm{DtN}$ is this same outgoing operator at wavenumber $k$, at the corresponding sphere radius. In degree $l$ the exterior radial factor for a trace at $R$ is $h_l^{(1)}(kr)/h_l^{(1)}(kR)$, with radial derivative at $R$ exactly the given multiplier, in particular $ik-1/R$ in degree zero. We use it both in the truncated form and its incident load, and to continue the scattered correction into the exterior. At the radius $T$ below replace $R$ by $T$ in this formula.")
    t=t.replace("while the full physical pressure fails (Y19).",r"while the actual aperture input belongs to the ball in (Y18). For every input in this ball the positive pressure residual is at least $c\sqrt N/2$ by (Y19), so the second matching equality of (Y17) fails.")
    assert [i for i,(a,b) in enumerate(zip(raw.decode().splitlines(),t.splitlines(),strict=True),1) if a!=b]==[1430,2015]
    assert "fails (Y19)" not in t and r"prime}(R)/h" not in t
    return s,t

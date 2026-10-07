from pathlib import Path
import json,hashlib,difflib
task=Path(__file__).resolve().parent
phase=task.parents[1]
paths=[phase/'manuscript/sections/central.tex',phase/'manuscript/appendices/infinite_inverse.tex',phase/'manuscript/appendices/analytic_foundations.tex']
archive=task/'draft_before_lead_E0_review'
archive.mkdir(exist_ok=True)
records=[]
for path in paths:
    raw=path.read_bytes(); old=raw.decode()
    saved=archive/path.name
    if not saved.exists():saved.write_bytes(raw)
    s=old
    if path.name=='infinite_inverse.tex':
        s=s.replace(r'\bar q^{,l+1}',r'\bar q^{l+1}')
        s=s.replace(r'\sum_{j=0}^infty',r'\sum_{j=0}^{\infty}')
    if path.name=='analytic_foundations.tex':
        s=s.replace('R_{\nm ext}',r'R_{\mathrm{ext}}')
        s=s.replace('>max_I',r'>\max_I')
        s=s.replace(r'{r\choose j}',r'\binom rj')
        old_display=r'''\[
 \ell=(A_0-\bar q B_0)/b,\quad v_0=B_0,\quad
 v_n=\frac{2(B_n-\bar q^{n-1}A_n)}{1-\bar q^{2n}},\quad
 v_{-n}=\frac{2(\bar q^{n-1}A_n-\bar q^{2n}B_n)}{1-\bar q^{2n}},
 \quad V(w)=w\sum_{n\in\mathbb Z}v_nw^n.
\]'''
        new_display=r'''\begin{align*}
 \ell&=(A_0-\bar q B_0)/b,& v_0&=B_0,\\
 v_n&=\frac{2(B_n-\bar q^{n-1}A_n)}{1-\bar q^{2n}},&
 v_{-n}&=\frac{2(\bar q^{n-1}A_n-\bar q^{2n}B_n)}{1-\bar q^{2n}},\\
 V(w)&=w\sum_{n\in\mathbb Z}v_nw^n.&&
\end{align*}'''
        assert old_display in s
        s=s.replace(old_display,new_display)
    if path.name=='central.tex':
        s=s.replace(r' H_\infty>\max_{Q\in I}',r' H_0>H_\infty>\max_{Q\in I}')
        old_display=r'''\[
 \psi_l(x)=(2l+1)!!j_l(r)P_l(x_3/r),\quad r^2=x\mathbin\cdot x,
 \qquad
 X_L=\left\{g=\sum_{l\ge0}a_l\psi_l:
              \|g\|_L=\sum_{l\ge0}|a_l|L^l<\infty\right\}.
\]'''
        new_display=r'''\begin{gather*}
 \psi_l(x)=(2l+1)!!j_l(r)P_l(x_3/r),\qquad r^2=x\mathbin\cdot x,\\
 X_L=\left\{g=\sum_{l\ge0}a_l\psi_l:
              \|g\|_L=\sum_{l\ge0}|a_l|L^l<\infty\right\}.
\end{gather*}'''
        assert old_display in s
        s=s.replace(old_display,new_display)
    path.write_text(s,encoding='utf-8',newline='\n')
    (task/(path.stem+'_lead_E0.diff')).write_text(''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile='draft_before_lead_E0_review/'+path.name,tofile=str(path.relative_to(phase)))),encoding='utf-8',newline='\n')
    records.append({'path':str(path.relative_to(phase)),'before_sha256':hashlib.sha256(raw).hexdigest(),'after_sha256':hashlib.sha256(s.encode()).hexdigest(),'classification':'E0 except explicit H0>Hinfinity condition E1 already supplied in frozen iteration','changes':'Restore TeX escapes and ext subscript; remove stray exponent commas; binom; split overflowing displays; state positive width ordering.'})
(task/'LEAD_E0_CORRECTIONS.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
print(json.dumps(records,indent=2))

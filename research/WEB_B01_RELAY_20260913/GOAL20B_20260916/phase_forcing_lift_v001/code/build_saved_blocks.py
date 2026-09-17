"""Form selected original rational array blocks, without claiming PDE equality."""
from pathlib import Path
from fractions import Fraction
import argparse,json
from integer_matrices import *

def main():
    p=argparse.ArgumentParser();p.add_argument('--web-root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();refuse(a.out)
    version=Path(__file__).resolve().parents[1]
    old=a.web_root/'WEB-B01-R026/v031_goal20_schur_feedback/run1'
    names=['mixed384/mixed_matrix.txt','feedback256/schur_inverse.txt','feedback256/schur_Y.txt']
    expected=json.loads((version/'inputs/PROPOSAL.json').read_text())['source_files']
    for s in names:
        if sha(old/s)!=expected[s]:raise ValueError(f'original input mismatch: {s}')
    M,R,Yc=[read_decimal(old/s) for s in names]
    if (len(M),len(M[0]),len(R),len(R[0]),len(Yc),len(Yc[0]))!=(771,771,259,259,256,259):raise ValueError('original dimensions')
    low=list(range(128))+list(range(384,514));high=list(range(128,384))+list(range(514,770));cols=list(range(128,384))+list(range(512,768))
    D=from_fractions([[M[i][j]for j in cols]for i in high]);B=from_fractions([[M[i][j]for j in cols]for i in low])
    w=[8]*128+[1]*128+[10**6,100,10]
    Rph=from_fractions([[R[i][j]/w[i] for j in range(258)]for i in range(259)])
    Y=[[Fraction(0)]*512 for _ in range(258)]
    for i in range(258):
        for k in range(128):Y[i][k]=Yc[k][i];Y[i][256+k]=Yc[128+k][i]
    Yi=from_fractions(Y)
    for n,obj in [('D384',D),('B_phase',B),('R_phase',Rph),('Y_extended',Yi)]:save_interval(a.out/f'{n}.interval.txt',obj)
    report={'source_sha256':{s:sha(old/s)for s in names},'high_input_modes':[128,383],'high_output_inner':[128,383],'high_output_outer':[131,386], 'low_phase_output_original_rows':low,'selected_high_output_original_rows':high,'selected_high_input_original_columns':cols,'physical_operator_equality_claimed':False,'amplitude_omitted_before_Rhat_multiplication':True,'shapes':{'D':[512,512],'B':[258,512],'R_phase':[259,258],'Y_extended':[258,512]},'outputs':{n.name:sha(n)for n in a.out.glob('*.interval.txt')}}
    (a.out/'blocks.json').write_text(json.dumps(report,indent=2)+'\n');print('ORIGINAL_ARRAY_BLOCKS_FIXED; PHYSICAL_EQUALITY_NOT_CLAIMED')
if __name__=='__main__':main()

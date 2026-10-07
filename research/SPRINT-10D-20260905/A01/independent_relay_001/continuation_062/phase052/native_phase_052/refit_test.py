from response_search import *
name=sys.argv[1] if len(sys.argv)>1 else 'run_a'
d=json.loads((ROOT/(name+'.json')).read_text());x=d['x'];L=d['L'];rows=[]
configs=[(28,65,64,.65,1e-13),(40,101,128,.75,1e-15),(56,141,192,.8,1e-16)]
for ns,nfit,nphi,sf,reg in configs:
    m=Model(L,ns,nfit,65,nphi,sf,reg);r,meta=m.evaluate(x);rep=m.report(x,513)
    row={'config':{'ns':ns,'nfit':nfit,'nphi':nphi,'sf':sf,'reg':reg},'cost':sum(z*z for z in r),'meta':meta,'independent':rep}
    rows.append(row);(ROOT/(name+'_refit.json')).write_text(json.dumps({'source':name+'.json','x':x,'rows':rows,'status':'diagnostic_only'},indent=2))
    print(json.dumps({**row,'independent':{k:v for k,v in rep.items() if 'values' not in k}}),flush=True)

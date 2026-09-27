function real_geometry_test()
% C088 R5: exploratory actual-geometry Dirichlet solves by interior MFS.
% This is NOT a validated numerical certificate or an exact same-data pair.
out=fileparts(mfilename('fullpath'));
diary(fullfile(out,'matlab_raw.log')); diary on;
rng(8825); format long g;
fprintf('C088 R5 real geometry test UTC %s\n',char(datetime('now','TimeZone','UTC')));
fprintf('MATLAB %s\n',version);
Nsrc=220; Nt=18; Np=36;
[dirs,w]=sphquad(Nt,Np); src=fibonacci(Nsrc);
dirsFar=dirs; wFar=w;
base=[0 0 0 0];
inner=solve_shape(base,false,src,dirs,w,dirsFar,wFar);
save(fullfile(out,'initial_inner.mat'),'inner');
initial=solve_shape(base,true,src,dirs,w,dirsFar,wFar);
report0=assess_pair(inner,initial,dirsFar,wFar);
fprintf('INITIAL %s\n',jsonencode(report0));
history=[]; count=0;
opts=optimset('MaxIter',45,'MaxFunEvals',95,'TolX',2e-3,'TolFun',1e-6,'Display','iter');
[vbest,objbest,exitflag,output]=fminsearch(@objective,[0 0 0],opts);
abest=[vbest(:)' 0]; best=solve_shape(abest,true,src,dirs,w,dirsFar,wFar);
reportBest=assess_pair(inner,best,dirsFar,wFar);
fprintf('BEST %s\n',jsonencode(reportBest));
save(fullfile(out,'exploratory_run.mat'),'inner','initial','best','report0','reportBest','history','vbest','objbest','exitflag','output');
fid=fopen(fullfile(out,'exploratory_result.json'),'w'); fwrite(fid,jsonencode(struct('grade','EXPLORATORY_UNCERTIFIED','k_dimensionless',1,'incident','exp(i z), coefficient one','source_count',Nsrc,'fit_polar_count',Nt,'fit_azimuth_count',Np,'initial',report0,'best',reportBest,'parameters',vbest,'exitflag',exitflag,'optimization',output,'history',history)),'char'); fclose(fid);
% Refine the actual boundary solves at the same chosen legal shapes.
refinement=[];
for ns=[330 480]
 [dr,wr]=sphquad(26,52); sr=fibonacci(ns);
 i2=solve_shape(base,false,sr,dr,wr,dr,wr);
 b2=solve_shape(abest,true,sr,dr,wr,dr,wr);
 rep=assess_pair(i2,b2,dr,wr); rep.source_count=ns;
 refinement=[refinement;rep]; %#ok<AGROW>
 fprintf('REFINEMENT %s\n',jsonencode(rep));
 save(fullfile(out,sprintf('refinement_%d.mat',ns)),'i2','b2','rep');
end
fid=fopen(fullfile(out,'refinement_result.json'),'w'); fwrite(fid,jsonencode(refinement),'char'); fclose(fid);
fprintf('END UTC %s\n',char(datetime('now','TimeZone','UTC'))); diary off;

 function val=objective(v)
  count=count+1;
  a=[v(:)' 0];
  % Analytic pointwise gap >= pi-|a0|-|a1|-|a2|. Enforce gap>=1.5.
  gap=pi-sum(abs(a));
  if gap<1.5
   val=10+100*(1.5-gap)^2; return;
  end
  oo=solve_shape(a,true,src,dirs,w,dirsFar,wFar);
  rr=assess_pair(inner,oo,dirsFar,wFar);
  val=rr.far_L2_quadrature^2+100*(oo.fit_L2^2+inner.fit_L2^2);
  row=[count a val rr.far_L2_quadrature oo.fit_L2 gap];
  history=[history;row]; %#ok<AGROW>
  fprintf('EVAL %s\n',jsonencode(row));
 end
end

function r=radial(d,a,outer)
x=d(:,1); y=d(:,2); z=d(:,3);
r=5+0.6*(3*z.^2-1)/2+0.4*x.*(x.^2-3*y.^2)+0.25*x.*z;
if outer
 r=r+pi+a(1)+a(2)*(3*z.^2-1)/2+a(3)*x.*(x.^2-3*y.^2)+a(4)*x.*z;
end
end

function s=solve_shape(a,outer,src,dirs,w,fd,fw)
r=radial(dirs,a,outer); X=dirs.*r;
% Certified analytically positive radial lower bounds, not sampled minima.
rlo=5-.6-.4-.125;
if outer, rlo=rlo+pi-abs(a(1))-abs(a(2))-abs(a(3))-.5*abs(a(4)); end
asrc=.79*rlo; Z=src*asrc;
R=distmat(X,Z); A=exp(1i*R)./(4*pi*R); p=exp(1i*X(:,3));
Aw=A.*sqrt(w); rhs=-p.*sqrt(w);
[Q,S,V]=svd(Aw,'econ'); sigma=diag(S); cutoff=1e-12*sigma(1); keep=sigma>cutoff;
c=V(:,keep)*((Q(:,keep)'*rhs)./sigma(keep));
e=p+A*c;
% Holdout points differ from all fit points.
[dh,wh]=sphquad(31,63); dh=dh*[cos(.031) -sin(.031) 0;sin(.031) cos(.031) 0;0 0 1];
rh=radial(dh,a,outer); Xh=dh.*rh; Rh=distmat(Xh,Z);
eh=exp(1i*Xh(:,3))+exp(1i*Rh)./(4*pi*Rh)*c;
F=exp(-1i*(fd*Z'))*c/(4*pi);
s=struct('parameters',a,'outer',outer,'source_radius',asrc,'sources',Z,'coefficients',c,'fit_L2',sqrt(sum(w.*abs(e).^2)),'fit_max',max(abs(e)),'holdout_L2',sqrt(sum(wh.*abs(eh).^2)),'holdout_max',max(abs(eh)),'condition_estimate',sigma(1)/sigma(end),'retained_rank',sum(keep),'coefficient_l1',sum(abs(c)),'radial_lower_bound',rlo,'radial_upper_bound',5+.6+.4+.125+outer*(pi+sum(abs(a))),'far',F,'far_L2',sqrt(sum(fw.*abs(F).^2)));
% Crude analytic Lipschitz bound for the WHOLE surface trace in angular metric.
% Polynomial bounds: |grad P2|<=3, |grad Re(x+iy)^3|<=3, |grad xz|<=1.
Lr=1.8+1.2+.25+outer*(3*abs(a(2))+3*abs(a(3))+abs(a(4)));
distlo=rlo-asrc;
gradfield=1+sum(abs(c))*(1/distlo+1/distlo^2)/(4*pi);
s.whole_wall_angular_Lipschitz_bound=(s.radial_upper_bound+Lr)*gradfield;
% A latitude-longitude covering using holdout rings incl pole distance.
zs=unique(dh(:,3)); th=sort(acos(max(-1,min(1,zs))));
h=max([th(1),pi-th(end),max(diff(th))/2])+pi/63;
s.holdout_covering_radius_upper=h;
s.whole_wall_sup_upper_uncertified_arithmetic=s.holdout_max+h*s.whole_wall_angular_Lipschitz_bound;
end

function r=assess_pair(i,o,fd,w)
dif=o.far-i.far; Z=[o.sources;i.sources]; c=[o.coefficients;-i.coefficients];
R=distmat(Z,Z); G=ones(size(R)); nz=R>0; G(nz)=sin(R(nz))./R(nz);
norm2=real(c'*G*c)/(4*pi);
r=struct('far_L2_quadrature',sqrt(sum(w.*abs(dif).^2)),'far_L2_sinc_Gram',sqrt(max(0,norm2)),'Gram_raw_squared',norm2,'far_relative',sqrt(sum(w.*abs(dif).^2))/max(i.far_L2,o.far_L2),'inner_fit_L2',i.fit_L2,'outer_fit_L2',o.fit_L2,'inner_holdout_max',i.holdout_max,'outer_holdout_max',o.holdout_max,'inner_whole_wall_sup_bound',i.whole_wall_sup_upper_uncertified_arithmetic,'outer_whole_wall_sup_bound',o.whole_wall_sup_upper_uncertified_arithmetic,'gap_lower_bound',pi-sum(abs(o.parameters)),'inner_coefficient_l1',i.coefficient_l1,'outer_coefficient_l1',o.coefficient_l1,'inner_condition',i.condition_estimate,'outer_condition',o.condition_estimate);
end

function D=distmat(X,Z)
D=sqrt(max(0,sum(X.^2,2)+sum(Z.^2,2)'-2*X*Z'));
end

function X=fibonacci(n)
j=(0:n-1)'; z=1-2*(j+.5)/n; t=pi*(3-sqrt(5))*j; rr=sqrt(1-z.^2); X=[rr.*cos(t) rr.*sin(t) z];
end

function [D,W]=sphquad(nt,np)
j=(1:nt-1)'; b=j./sqrt(4*j.^2-1); [V,T]=eig(diag(b,1)+diag(b,-1)); [z,ix]=sort(diag(T)); wz=2*V(1,ix).^2;
ph=(0:np-1)*2*pi/np; [PH,Z]=meshgrid(ph,z); RR=sqrt(1-Z.^2); D=[RR(:).*cos(PH(:)),RR(:).*sin(PH(:)),Z(:)]; W=repmat(wz(:),np,1)*2*pi/np;
end

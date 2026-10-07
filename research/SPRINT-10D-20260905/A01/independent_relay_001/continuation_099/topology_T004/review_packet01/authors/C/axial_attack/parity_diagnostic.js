function parityDiagnostic(result){
  const rows=result.farfield_samples,n=rows.length;
  let oddCos=0,evenSin=0,identityError=0;
  for(let i=0;i<n;i++){
    const a=rows[i],b=rows[n-1-i],weight=(i===0||i===n-1)?0.5:1;
    const fc=[(a.plus[0]+b.minus[0])/2,(a.plus[1]+b.minus[1])/2];
    const fcm=[(b.plus[0]+a.minus[0])/2,(b.plus[1]+a.minus[1])/2];
    const fs=[(a.plus[1]-b.minus[1])/2,-(a.plus[0]-b.minus[0])/2];
    const fsm=[(b.plus[1]-a.minus[1])/2,-(b.plus[0]-a.minus[0])/2];
    const oc=[(fc[0]-fcm[0])/2,(fc[1]-fcm[1])/2];
    const es=[(fs[0]+fsm[0])/2,(fs[1]+fsm[1])/2];
    oddCos+=weight*(oc[0]*oc[0]+oc[1]*oc[1])/(n-1);
    evenSin+=weight*(es[0]*es[0]+es[1]*es[1])/(n-1);
    identityError=Math.max(identityError,Math.hypot(2*oc[0]-2*es[1]-a.difference[0],2*oc[1]+2*es[0]-a.difference[1]));
  }
  return {odd_cos_response_rms:Math.sqrt(oddCos),even_sin_response_rms:Math.sqrt(evenSin),recombined_rms:2*Math.sqrt(oddCos+evenSin),algebraic_identity_sample_error:identityError,status:"UNCERTIFIED_PHYSICAL_DIAGNOSTIC"};
}

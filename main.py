import json,os;M=lambda a:sorted(a)[len(a)//2];d=json.load(open("/input/"+os.listdir("/input")[0]));T,V=d.values();s=sorted(V);c=max([s[i]for i in range(len(s)//2)if s[i+1]>s[i]*1.4]+[0]);A=[p for p in zip(T,V)if p[1]>c];n=len(A);L="no_change";X,Y=zip(*A);Z=[M(Y[max(0,i-1):i+2])for i in range(n)];B=sorted(Z[:n//3])[n//5];H=B*1.16;k=next((i for i in range(n)if Z[i]>H and sum(z>H for z in Z[i:i+8])>5),-1);u=next((i for i in range(n)if Z[i]>H),-1)
if k>=0:
 P=n-k;lm=M(Z[k+P*2//3:]);L="spike_recovery"if lm*lm<B*max(Z[k:]) else"sustained_rise"if lm/M(Z[k:k+P//3])>1.15 else"step_stable"
elif X[-1]-X[u]<7 and Z[-1]>H:L="insufficient_data"
if n<15 or X[-1]-X[0]<14:L="insufficient_data";k=-1
open("/output/"+os.listdir("/input")[0][:-3]+".out","w").write(json.dumps({"onset_time":[*X,None][k],"label":L}))

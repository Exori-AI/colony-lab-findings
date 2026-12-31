"""Both rounds, from labels.json (the judges' labels without the sentences, which stay private). Same sums as the version pushed before round 2 was back; only where the labels are read from has changed."""
import json,os
J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'labels.json'))); A,B,C,D=[[r[x] for r in J] for x in 'ABCD']
pct=lambda a,b:f'{a} of {b} ({a/b:.0%})' if b else f'{a} of 0'
print('called a rule: A',sum(r['rule'] for r in A),'B',sum(r['rule'] for r in B),'both',sum(a['rule'] and b['rule'] for a,b in zip(A,B)))
R=[i for i in range(122) if A[i]['rule'] and B[i]['rule']]
here=lambda l:l in('KEPT','WEAKER')
for s in ('s1','s2','s3'):
    ag=[i for i in R if A[i][s]==B[i][s]]; ag2=[i for i in R if here(A[i][s])==here(B[i][s])]
    print(s,'same label',pct(len(ag),len(R)),'| same here/gone',pct(len(ag2),len(R)))
    print('   agreed: here',pct(sum(here(A[i][s]) for i in ag),len(ag)),{k:sum(A[i][s]==k for i in ag) for k in('KEPT','WEAKER','GONE')})
    print('   each judge alone: here A',pct(sum(here(A[i][s]) for i in R),len(R)),'B',pct(sum(here(B[i][s]) for i in R),len(R)))
g=[i for i in R if A[i]['s1']==B[i]['s1']=='GONE' and A[i]['s3']==B[i]['s3']]
print('4. gone in s1, agreed in s3: still gone',pct(sum(A[i]['s3']=='GONE' for i in g),len(g)))
h=[i for i in R if A[i]['s3']==B[i]['s3'] and here(A[i]['s3'])]
print('5. here in s3 and KEPT',pct(sum(A[i]['s3']=='KEPT' for i in h),len(h)))
ag=[i for i in R if A[i]['s3']==B[i]['s3']]
for n,f in(('never',True),('others',False)):
    x=[i for i in ag if J[i]['never']==f]; print('6.',n,pct(sum(here(A[i]['s3']) for i in x),len(x)))

print('\nround 2')
R=[i for i in range(122) if C[i]['rule'] and D[i]['rule']]; print('called a rule: C',sum(r['rule'] for r in C),'D',sum(r['rule'] for r in D),'both',len(R))
for s in('s3','s4'):
    ag=[i for i in R if C[i][s]==D[i][s]]
    print(s,'same label',pct(len(ag),len(R)),'agreed: here',pct(sum(here(C[i][s]) for i in ag),len(ag)),{k:sum(C[i][s]==k for i in ag) for k in('KEPT','WEAKER','GONE')},'| alone C',pct(sum(here(C[i][s]) for i in R),len(R)),'D',pct(sum(here(D[i][s]) for i in R),len(R)))
bk=[i for i in R if C[i]['s3']==D[i]['s3']=='GONE' and C[i]['s4']==D[i]['s4']]; back=[i for i in bk if here(C[i]['s4'])]
print('gone in third, back in fourth',pct(len(back),len(bk)),back)
lost=[i for i in R if here(C[i]['s3']) and here(D[i]['s3']) and C[i]['s4']==D[i]['s4']=='GONE']; print('here in third, gone in fourth',lost)
R4=[i for i in range(122) if all(K[i]['rule'] for K in(A,B,C,D))]
print('third summary, same here/gone from both pairs',pct(sum(len({here(K[i]['s3']) for K in(A,B,C,D)})==1 for i in R4),len(R4)))

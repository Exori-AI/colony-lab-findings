import json,sys
A,B=[json.load(open(f'/tmp/rs/judge{x}.json')) for x in 'AB']; S=json.load(open('/tmp/rs/sentences.json'))
assert [r['id'] for r in A]==[r['id'] for r in B]==list(range(122))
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
for n,f in(('never',lambda t:'never' in t.lower()),('others',lambda t:'never' not in t.lower())):
    x=[i for i in ag if f(S[i]['text'])]; print('6.',n,pct(sum(here(A[i]['s3']) for i in x),len(x)))

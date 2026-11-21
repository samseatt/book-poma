# Reproducible estimate for Interlude 11's figure "Context closes doors".
# Corpus: Volume I canon chapters and interludes 1-10 (letters a-z and space only).
# Every 10th 20,000-character block is held out for testing; Witten-Bell interpolated
# character n-gram model of orders 0-12; test loss scored on every 3rd held-out position.
# Deterministic: no random sampling.
import re,math,glob,json,collections
files=sorted(glob.glob('/mnt/user-data/outputs/0[1-9]-chapter.md')+glob.glob('/mnt/user-data/outputs/0[1-9]-interlude.md')+glob.glob('/mnt/user-data/outputs/10-*.md'))
txt=[]
for f in files:
    s=open(f).read()
    s=re.sub(r'<!--.*?-->','',s,flags=re.S)
    s=re.sub(r'^\[\^[^\]]+\]:.*$','',s,flags=re.M)      # footnote defs
    s=re.sub(r'\[\^[^\]]+\]','',s)
    s=re.sub(r'!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?','',s)  # figures
    s=re.sub(r'\$\$.*?\$\$','',s,flags=re.S); s=re.sub(r'\$[^$]*\$','',s)
    s=re.sub(r'```.*?```','',s,flags=re.S)
    s=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',s)
    txt.append(s)
s=' '.join(txt).lower()
s=re.sub(r'[^a-z]+',' ',s); s=re.sub(' +',' ',s)
print(len(files),'files',len(s),'chars')
# split by files order: hold out every 10th block of 20k chars
B=20000; blocks=[s[i:i+B] for i in range(0,len(s),B)]
test=''.join(b for i,b in enumerate(blocks) if i%10==5); train=''.join(b for i,b in enumerate(blocks) if i%10!=5)
A=27
def model(K):
    cnt=[collections.defaultdict(collections.Counter) for _ in range(K+1)]
    for k in range(K+1):
        c=cnt[k]
        for i in range(k,len(train)):
            c[train[i-k:i]][train[i]]+=1
    return cnt
K=12; cnt=model(K)
def prob(ctx,ch,k):
    # Witten-Bell interpolation down to uniform
    if k<0: return 1/A
    c=cnt[k].get(ctx[len(ctx)-k:] if k>0 else '')
    lower=prob(ctx,ch,k-1)
    if not c: return lower
    n=sum(c.values()); t=len(c)
    return (c[ch]+t*lower)/(n+t)
res=[(-1,math.log2(A))]
for k in range(0,K+1):
    tot=0;N=0
    for i in range(K,len(test),3):
        ctx=test[i-k:i] if k>0 else ''
        tot+=-math.log2(prob(test[max(0,i-K):i],test[i],k)); N+=1
    res.append((k,tot/N)); print(k,round(tot/N,3))
json.dump(res,open('ngram.json','w'))
import csv,hashlib
with open('ngram-results.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['context_letters','test_bits_per_letter']); w.writerow(['none (uniform over 27)',f'{math.log2(27):.4f}'])
    for k,b in res[1:]: w.writerow([k,f'{b:.4f}'])
with open('ngram-corpus.txt','w') as f:
    f.write(f'chars after cleaning: {len(s)}; train {len(train)}; test {len(test)}\n')
    for fn in files: f.write(fn.split('/')[-1]+'  sha256:'+hashlib.sha256(open(fn,'rb').read()).hexdigest()[:16]+'\n')

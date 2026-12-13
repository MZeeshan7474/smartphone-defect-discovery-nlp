import json,re,random,itertools
from collections import Counter
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
import numpy as np
from pathlib import Path
P=Path(__file__).parent
random.seed(42)
# Authored synthetic examples; no original Amazon reviews or model weights.
issues={
'Battery':['battery drains quickly','battery loses power overnight','battery will not hold a charge','battery dies before noon','battery percentage drops suddenly'],
'Charging':['charging port stopped working','phone will not charge','charger disconnects repeatedly','charging cable does not connect','phone charges intermittently'],
'Display':['screen flickers randomly','touchscreen does not respond','display has dead pixels','screen turns black unexpectedly','touch input stops responding'],
'Camera':['camera refuses to open','rear camera stopped working','pictures are distorted','camera cannot focus','front camera produces black images'],
'Audio':['speaker stopped working','microphone cuts out','sound is distorted','earpiece has no audio','calls have no sound'],
'Software':['phone keeps freezing','apps crash after the update','device reboots repeatedly','software update causes errors','phone shuts down randomly'],
'Connectivity':['wifi disconnects repeatedly','bluetooth will not connect','mobile signal keeps dropping','network connection fails','phone cannot receive calls'],
'Complaint':['device arrived damaged','phone was delivered broken','received a defective device','had to return the faulty phone','replacement phone also failed']}
positive=['battery lasts all day','phone charges normally','screen responds smoothly','camera works perfectly','sound is clear','apps run smoothly','wifi stays connected','device arrived in excellent condition','phone has no issues','nothing is broken','battery does not drain quickly','screen does not flicker','apps do not crash','the phone does not freeze','the charging port works well']
negative_no=['I dislike the color','the price is too high','the design is not my favorite','I wish it had a larger screen','delivery was late but the phone works normally','I prefer the older model']
intros=['','After two weeks, ','I bought this phone recently. ','The design looks great, but ','In daily use, ','My experience so far: ','For my new device, ']
ends=['.','. I noticed this during normal use.','. This is my honest feedback.','. I use it every day.','. I wanted to share my experience.']
rows=[]
for cat,phrases in issues.items():
 for phrase in phrases:
  for pre,end in itertools.product(intros,ends): rows.append((pre+phrase+end,1,cat))
for phrase in positive+negative_no:
 for pre,end in itertools.product(intros,ends): rows.append((pre+phrase+end,0,'None'))
random.shuffle(rows)
# Preserve negation; strip brand terms, punctuation; retain lexical order.
def clean(s):return ' '.join(t for t in re.findall(r"[a-z]+(?:'[a-z]+)?",s.lower().replace('’',"'")) if t not in {'apple','iphone','samsung','galaxy','amazon'})
texts=[clean(x[0]) for x in rows]; y=np.array([x[1] for x in rows]); vec=CountVectorizer(ngram_range=(1,3),binary=True,min_df=2,token_pattern=r"(?u)\b[a-z]+(?:'[a-z]+)?\b"); X=vec.fit_transform(texts); names=vec.get_feature_names_out(); A=np.asarray(X[y==1].sum(0)).ravel(); B=np.asarray(X[y==0].sum(0)).ravel(); C=sum(y==1)-A; D=sum(y==0)-B; N=len(y)
# Signed phi coefficient, demo variant, not paper CC exact normalization.
cc=(A*D-B*C)/np.sqrt(np.maximum((A+B)*(C+D)*(A+C)*(B+D),1))
smoke={n:float(s) for n,s in zip(names,cc) if s>0.025}; model=LogisticRegression(max_iter=1000).fit(X,y)
models={'lexical':{'weights':dict(zip(names,model.coef_[0].tolist())), 'bias':float(model.intercept_[0])}}
idx=[i for i,n in enumerate(names) if n in smoke]; sm=LogisticRegression(max_iter=1000).fit(X[:,idx],y);models['smoke']={'weights':{names[i]:float(w) for i,w in zip(idx,sm.coef_[0])},'bias':float(sm.intercept_[0])}
data={'models':models,'smoke':smoke,'issues':issues,'count':len(rows),'examples':[{'review':p+q+'.','label':1,'category':k} for k,v in issues.items() for q in v for p in ['','The phone looks good, but ']]+[{'review':q+'.','label':0,'category':'None'} for q in positive+negative_no]}
(P/'model.json').write_text(json.dumps(data,separators=(',',':')))
print(len(rows),len(names),len(smoke))

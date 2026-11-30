import json,re
W=json.load(open('audio/words.json')); s=lambda i:W[i]['s']
END=round(int((W[-1]['e']+.75)*30)/30,4)
spec=[('HOOK',0),('TEMP',8),('APP',11),('EMERG',19),('KULFI',25),('ANDA',33),('QUETTA',37),('TRUNK',47),('SMELL',52),('SWEATER',62),('CLASS5',66),('NAYA',73),('MONKEY',78),('SECOND',83),
('BASECAMP',94),('CHAISOUP',106),('VICKS',113),('HALDI',122),('UNCLE',132),('UNCLEQ',140),('SIBERIA',142),('PHONE',149),('CALL',153),('HAYE',161),('MURREE',169),('SIXHRS',177),
('AIRPORT',186),('WALKOUT',197),('ICECREAM',206),('DADISHOCK',210),('GARMI',215),('CARHEAT',224),('WINDOWDN',233),('BANDKARO',238),('ATHAARA',241),('PANKHA',249),('INSULT',259),
('NIGHT',272),('EIGHTEEN',282),('ONEROOM',284),('TWOAM',292),('GASGAYI',299),('NOGAS',302),('MORNING',315),('DIDNOT',323),('ACHOO',326),('NIMONIA',342),('HALKA',347),('JACKET',355),
('GARMIAA',364),('KULFIBACK',369),('TWODAYS',378),('MURREEBACK',389),('BUZZ',399),('NAHI',406),('MUFFLER',407),('CTA',419)]
WI=dict(spec)
seq=[(n,0.0 if i==0 else round(round((s(i)-.12)*30)/30,3)) for n,i in spec]
assert all(seq[i][1]<seq[i+1][1] for i in range(len(seq)-1))
p='shots_kw.py'; t=open(p).read(); t=re.sub(r'^SEQ=.*$','SEQ='+repr(seq),t,flags=re.M); t=re.sub(r'^END=.*$','END=%r'%END,t,flags=re.M); t=re.sub(r'^WI=.*$','WI=%r'%WI,t,flags=re.M); open(p,'w').write(t)
print(' | '.join('%d %s %.2f'%(i+1,n,(seq[i+1][1] if i+1<len(seq) else END)-x) for i,(n,x) in enumerate(seq)))
print('END',END,'frames',round(END*30),'shots',len(seq))

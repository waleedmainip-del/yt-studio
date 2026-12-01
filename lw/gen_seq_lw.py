import json,re
W=json.load(open('audio/words.json')); s=lambda i:W[i]['s']
END=round(int((W[-1]['e']+.75)*30)/30,4)
spec=[('HOOK',0),('COLD',9),('FOG',13),('BIKE',17),('DEC',26),('HAND',35),('SALAAM',42),('REPLY',51),('SIXAM',56),('ALARM',62),('UTHO',66),('SURAJ',74),('BILALREF',81),
('KITCHEN',93),('BILAL',101),('AUNTY',113),('BATH',121),('GAS',128),('PENGUIN',139),('LBATH',144),('PERFUME',157),('PHUPPO',164),('KAMZOR',173),('PAIT',180),
('THINFAT',187),('SHAADI',200),('DECIDE',206),('BECAUSE',216),('ONECD',228),('FROZEN',233),('SARBARAH',255),('ZIMMEDARI',263),('CHOTI',270),('CARD',276),
('HALWA',282),('EVERYONE',290),('WON',295),('GEAR',297),('EYES',301),('LEFT',313),('GADHA',317),('IDEA',319),('TRUCK',325),('FORTY',332),('CLEARED',339),
('GUJ',344),('YEH',346),('JIAYAN',349),('BUZZ',358),('SMOG',363),('CHUTTI',373),('NOTHING',377),('HOME',384),('HALWA2',393),('MAZAY',399),('TODAY',404),('CTA',414)]
WI=dict(spec)
seq=[(n,0.0 if i==0 else round(round((s(i)-.12)*30)/30,3)) for n,i in spec]
assert all(seq[i][1]<seq[i+1][1] for i in range(len(seq)-1))
p='shots_lw.py'; t=open(p).read(); t=re.sub(r'^SEQ=.*$','SEQ='+repr(seq),t,flags=re.M); t=re.sub(r'^END=.*$','END=%r'%END,t,flags=re.M); t=re.sub(r'^WI=.*$','WI=%r'%WI,t,flags=re.M); open(p,'w').write(t)
print(' | '.join('%d %s %.2f'%(i+1,n,(seq[i+1][1] if i+1<len(seq) else END)-x) for i,(n,x) in enumerate(seq)))
print('END',END,'frames',round(END*30),'shots',len(seq))

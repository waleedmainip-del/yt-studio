# narration words -> audio/seq.json (shot cuts) + audio/words.json (caption words tagged with their shot)
import json
A='/home/claude/ouii/audio/'; W=json.load(open(A+'words_n.json'))
SPEC=[('TOWN',0),('ALLDAY',6),('EAT3',13),('GUESTS',17),('AFTER',28),('TEENDAY',37),('HAMZA1',50),('AMMI',60),('ELSE',66),('PAYE',70),('CHANAY',75),('BBQ',80),('TWO',85),('DESSERT',91),
      ('H_wide',99),('H_close',106),('B_reveal',110),('B_fries',117),('R_wide',121),('R_low',127),('T_throat',133),('F_full',141),('D_table',150),('D_bowls',156),('O_once',162),('O_box',172),('Z_hamza',184),('HOLIDAY',194),('FIESTA',202)]
seq=[[k,0.0 if n==0 else round(round((W[i]['s']-.12)*30)/30,4)] for n,(k,i) in enumerate(SPEC)]
END=round(int((W[-1]['e']+.75)*30)/30,4)
assert all(seq[i][1]<seq[i+1][1] for i in range(len(seq)-1))
out=[]
for i,w in enumerate(W):
    key=[k for k,j in SPEC if j<=i][-1]
    out.append(dict(w=w['w'].upper().strip('.,!?:…"'),t0=w['s'],t1=w['e'],key=key,raw=w['w'],i=i))
json.dump(out,open(A+'words.json','w')); json.dump(dict(seq=seq,end=END),open(A+'seq.json','w'))
print(' | '.join('%d %s %.2f'%(i+1,k,(seq[i+1][1] if i+1<len(seq) else END)-t) for i,(k,t) in enumerate(seq))); print('END',END,'frames',round(END*30),'shots',len(seq))

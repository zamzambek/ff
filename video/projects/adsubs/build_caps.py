import json
# слово+N — одно отображаемое слово покрывает N распознанных; *...* — ключевое
T={
'part1':"""Урматтуу ата-энелер, балаңыздын келечекте *Медакадемияга* өтүп, *врач* болушун кыялдансаңыз, анда бул кабар сиздер үчүн.
Жыл сайын *миңдеген* окуучу медициналык академияга тапшырууну каалайт.
Бирок алардын көптөрү ОРТдан химия жана биология предметтерден *аз упай* алып калгандыктан өз каалаган кесиптерине тапшыра албай калып жатат.
Алардын аз упай алып калуусунун себептеринин бири окуучулар темаларды *түшүнбөй* эле ар бир теманы *жатташат* жана айыл жергесинде *сапаттуу мугалимдердин* аздыгында болуп жатат.
Мен *Ахматов Замзамбек.*""",
'part2':"""Химия предмети боюнча *республикалык олимпиадада* *1-орунду*+2 алгам жана ОРТда *150'дөн 148* упай алып, *4 жылдан* бери окуучуларды ийгиликтүү медициналык окуу жайларга тапшыруусуна даярдап келем.
Биз *Кайнап* онлайн окутуу борборубузда сабактарыбыз эң *жөнөкөй,* *жалпак* жана *современный* форматта өзүмдүн методикам+0 менен тартылган.
Толук+0 түрдө окуучуну *0дөн баштап* химия жана биология предметтерине даярдап салабыз.
Эгер сиз да балаңыздын келечекте *ак халат* кийип *врач* болуусун кааласаңыз, анда бизге *WhatsApp'тан* жазыңыз.
Биз сизге толук консультация берип, *пробный сабакты* жиберебиз.
Сиздер болса сабактардын сапатына ынанып+3 *курска* катталсаңыздар болот."""}
for p,txt in T.items():
  stt=[w for w in json.load(open(f'stt_{p}.json'))['words'] if w['type']=='word']
  words=[];open_=False;si=0;pend=0
  for tok in txt.split():
    n=1
    if '+' in tok and tok.rsplit('+',1)[1].isdigit(): tok,n=tok.rsplit('+',1);n=int(n)
    k=open_
    if tok.startswith('*'): k=True;tok=tok[1:]
    if tok.endswith('*'): tok=tok[:-1];open_=False
    else: open_=k
    if n==0: words.append([tok,k,None,None,pend]);pend+=1;continue   # делит следующий stt-слот
    grp=stt[si:si+n];si+=n
    s,e=grp[0]['start'],grp[-1]['end']
    # слова, ожидающие слот, делят его время поровну
    tot=pend+1;share=[s+(e-s)*i/tot for i in range(tot+1)]
    j=0
    for w in words:
      if w[2] is None: w[2],w[3]=share[j],share[j+1];j+=1
    words.append([tok,k,share[j],share[j+1],0]);pend=0
    if words[-1][0].endswith(('.','!','?')): words[-1].append('end')
  assert si==len(stt),(p,si,len(stt))
  # нарезка на титры
  caps=[];cur=[]
  def flush():
    if cur: caps.append(cur.copy());cur.clear()
  for i,w in enumerate(words):
    glue=cur and cur[-1][1] and w[1] and not cur[-1][0].endswith((',','.'))
    if cur and not glue and (w[2]-cur[-1][3]>0.55 or len(' '.join(x[0] for x in cur+[w]))>36): flush()
    cur.append(w)
    nxt=words[i+1] if i+1<len(words) else None
    L=len(' '.join(x[0] for x in cur))
    if w[0].endswith(('.','!','?')) or (w[0].endswith(',') and L>18): flush()
  flush()
  out=[]
  for i,c in enumerate(caps):
    a=c[0][2]-0.06; b=c[-1][3]+0.45
    if i+1<len(caps): b=min(b,caps[i+1][0][2]-0.06)
    out.append([round(a,3),round(b,3),[[w[0],w[1],round(w[2],3),round(w[3],3)] for w in c]])
  json.dump(out,open(f'kcaps_{p}.json','w'),ensure_ascii=False)
  for a,b,ws in out: print(f'{a:6.2f}-{b:6.2f}',' '.join(('*'+w[0]+'*') if w[1] else w[0] for w in ws))
  print()

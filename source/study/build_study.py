# -*- coding: utf-8 -*-
import json,re,base64,gzip,os,sys
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R+'/..'); import spec
G=json.load(open(R+'/geo.json')); M=json.load(open(R+'/../manifest.json')); LG=('fr','en','ar')
T={};cur=None
for l in open(R+'/content.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if l.startswith('@'): cur=l[1:]; T[cur]={}
    elif l and l[0]!='#': p=l.split('|'); assert len(p)==8,(cur,p[0],len(p)); T[cur][p[0]]=p[1:]
assert list(T)==[s['id'] for s in spec.S] and all(set(v)==set(LG) for v in T.values()),'content does not match the slides'
# ---- single bone names
P={'parietal bone':('Os pariétal','m','Parietal bone','العظم الجداري','m'),'temporal bone':('Os temporal','m','Temporal bone','العظم الصدغي','m'),'zygomatic bone':('Os zygomatique','m','Zygomatic bone','العظم الوجني','m'),'maxilla':('Os maxillaire','m','Maxilla','الفك العلوي','m'),'nasal bone':('Os nasal','m','Nasal bone','العظم الأنفي','m'),'lacrimal bone':('Os lacrymal','m','Lacrimal bone','العظم الدمعي','m'),'palatine bone':('Os palatin','m','Palatine bone','العظم الحنكي','m'),'inferior nasal concha':('Cornet nasal inférieur','m','Inferior nasal concha','المحارة الأنفية السفلية','f'),'clavicle':('Clavicule','f','Clavicle','الترقوة','f'),'scapula':('Scapula','f','Scapula','لوح الكتف','m'),'humerus':('Humérus','m','Humerus','العضد','m'),'ulna':('Ulna','f','Ulna','الزند','m'),'radius':('Radius','m','Radius','الكعبرة','f'),'scaphoid':('Scaphoïde','m','Scaphoid','العظم الزورقي','m'),'lunate':('Lunatum','m','Lunate','العظم الهلالي','m'),'triquetral':('Triquétrum','m','Triquetrum','العظم المثلثي','m'),'pisiform':('Pisiforme','m','Pisiform','العظم الحمصي','m'),'trapezium':('Trapèze','m','Trapezium','العظم المربعي','m'),'trapezoid':('Trapézoïde','m','Trapezoid','العظم شبه المنحرف','m'),'capitate':('Capitatum','m','Capitate','العظم الكبير','m'),'hamate':('Hamatum','m','Hamate','العظم الكلابي','m'),'femur':('Fémur','m','Femur','عظم الفخذ','m'),'patella':('Patella','f','Patella','الرضفة','f'),'tibia':('Tibia','m','Tibia','الظنبوب','m'),'fibula':('Fibula','f','Fibula','الشظية','f'),'talus':('Talus','m','Talus','الكاحل','m'),'calcaneus':('Calcanéus','m','Calcaneus','العقب','m'),'navicular bone':('Naviculaire','m','Navicular','العظم الزورقي للقدم','m'),'cuboid bone':('Cuboïde','m','Cuboid','العظم النردي','m'),'medial cuneiform bone':('Cunéiforme médial','m','Medial cuneiform','العظم الإسفيني الإنسي','m'),'intermediate cuneiform bone':('Cunéiforme intermédiaire','m','Intermediate cuneiform','العظم الإسفيني المتوسط','m'),'lateral cuneiform bone':('Cunéiforme latéral','m','Lateral cuneiform','العظم الإسفيني الوحشي','m'),'sesamoid bone':('Os sésamoïde','m','Sesamoid bone','عظم سمسماني','m'),'ilium':('Ilion','m','Ilium','الحرقفة','f'),'ischium':('Ischion','m','Ischium','الإسك','m'),'pubis':('Pubis','m','Pubis','العانة','f')}
ONE={'Frontal bone':'frontal','Occipital bone':'occipital','Ethmoid':'ethmoide','Sphenoid bone':'sphenoide','Mandible':'mandibule'}
X={'Atlas':('Atlas (C1)','Atlas (C1)','الفهقة (C1)'),'Axis':('Axis (C2)','Axis (C2)','المحور (C2)'),'Manubrium':('Manubrium du sternum','Manubrium of sternum','قبضة القص'),'Body of sternum':('Corps du sternum','Body of sternum','جسم القص'),'Xiphoid process':('Processus xiphoïde','Xiphoid process','الناتئ الرهابي'),'Hyoid bone':('Os hyoïde','Hyoid bone','العظم اللامي'),'Vomer':('Vomer','Vomer','الميكعة')}
ORD={w:i+1 for i,w in enumerate('first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth'.split())}; RO=['','I','II','III','IV','V']
def sd(name,r,l): return (r if re.search(r'\bright\b',name.lower()) else l)
def bname(k):
    q={'SAC':('Sacrum','Sacrum','العجز'),'CCX':('Coccyx','Coccyx','العصعص')}
    if k in q: return q[k]
    cut={'ILI':'Right ilium','ISC':'Right ischium','PUB':'Right pubis','ILL':'Left ilium','ISL':'Left ischium','PUL':'Left pubis'}
    if k[0] in 'KL' and k[1:].isdigit(): N=('Right ' if k[0]=='K' else 'Left ')+[w for w,i in ORD.items() if i==int(k[1:])][0]+' costal cartilage'
    else: N=cut.get(k) or M[k]['name']
    if N in ONE: t=T[ONE[N]]; return tuple(t[g][0] for g in LG)
    if N in X: return X[N]
    n=N.lower(); D,Df=sd(N,('droit','gauche'),('droit','gauche')),0
    fm=sd(N,'droit','gauche'); ff=sd(N,'droite','gauche'); en=sd(N,'Right','Left'); am=sd(N,'الأيمن','الأيسر'); af=sd(N,'اليمنى','اليسرى')
    if 'disk' in n: return ('Disque intervertébral','Intervertebral disc','القرص بين الفقرات')
    m=re.match(r'(\w+) (thoracic|lumbar|cervical) vertebra',n)
    if m: c={'thoracic':('T','thoracique','الصدرية'),'lumbar':('L','lombaire','القطنية'),'cervical':('C','cervicale','العنقية')}[m[2]]; u=f'{c[0]}{ORD[m[1]]}'; return (f'Vertèbre {c[1]} {u}',f'{m[2].title()} vertebra {u}',f'الفقرة {c[2]} {u}')
    if 'tooth' in n: u='upper' in n; return ('Dent du haut' if u else 'Dent du bas','Upper tooth' if u else 'Lower tooth','سن علوية' if u else 'سن سفلية')
    m=re.match(r'(?:right|left) (\w+) (rib|costal cartilage|metacarpal bone|metatarsal bone)$',n)
    if m:
        i=ORD[m[1]]
        return {'rib':(f'Côte {i} {ff}',f'{en} rib {i}',f'الضلع {i} {am}'),'costal cartilage':(f'Cartilage costal {i} {fm}',f'{en} costal cartilage {i}',f'الغضروف الضلعي {i} {am}'),'metacarpal bone':(f'Métacarpien {RO[min(i,5)]} {fm}',f'{en} metacarpal {RO[min(i,5)]}',f'عظم مشط اليد {RO[min(i,5)]} {am}'),'metatarsal bone':(f'Métatarsien {RO[min(i,5)]} {fm}',f'{en} metatarsal {RO[min(i,5)]}',f'عظم مشط القدم {RO[min(i,5)]} {am}')}[m[2]]
    m=re.match(r'(distal|middle|proximal) phalanx of (right|left) (.+)$',n)
    if m:
        a={'distal':('distale','البعيدة'),'middle':('moyenne','الوسطى'),'proximal':('proximale','القريبة')}[m[1]]
        f={'thumb':('pouce','الإبهام'),'index finger':('index','السبابة'),'middle finger':('majeur','الوسطى'),'ring finger':('annulaire','البنصر'),'little finger':('auriculaire','الخنصر'),'big toe':('gros orteil','إصبع القدم الكبير'),'second toe':('2e orteil','إصبع القدم 2'),'third toe':('3e orteil','إصبع القدم 3'),'fourth toe':('4e orteil','إصبع القدم 4'),'little toe':('5e orteil','إصبع القدم 5')}[m[3]]
        return (f'Phalange {a[0]}, {f[0]} {fm}',f'{m[1].title()} phalanx, {m[2]} {m[3]}',f'السلامية {a[1]}، {f[1]}، {"الجهة "+af}')
    b=re.sub(r' of (right|left) foot','',re.sub(r'^(right|left) ','',n)); f=P[b]
    return (f'{f[0]} {fm if f[1]=="m" else ff}',f'{en} {f[2][0].lower()+f[2][1:]}',f'{f[3]} {am if f[4]=="m" else af}')
keys=[o['k'] for o in G['obj']]; names={k:bname(k) for k in keys}
CUT={'ILI':'ILL','ISC':'ISL','PUB':'PUL'}; byn={}
for k in keys:
    if k in M: byn.setdefault(M[k]['name'].lower(),[]).append(k)
def twin(k):
    if k in CUT: return [CUT[k]]
    if k not in M or 'right' not in M[k]['name'].lower(): return []
    return byn.get(M[k]['name'].lower().replace('right','left'),[])
REG=[('crane',('Crâne et face','Skull and face','الجمجمة والوجه'),['frontal','parietal','occipital','temporal','sphenoide','ethmoide','zygomatique','maxillaire','mandibule','nasal','lacrymal']),('rachis',('Colonne vertébrale','Vertebral column','العمود الفقري'),['rachis','cervicales','atlas','thoraciques','lombaires','sacrum','coccyx']),('thorax',('Cage thoracique','Rib cage','القفص الصدري'),['sternum','cotes']),('msup',('Membres supérieurs','Upper limbs','الطرفان العلويان'),['clavicule','scapula','humerus','ulna','radius','carpe','metacarpe','phalanges_main']),('bassin',('Bassin','Pelvis','الحوض'),['coxal']),('minf',('Membres inférieurs','Lower limbs','الطرفان السفليان'),['femur','patella','tibia','fibula','tarse','metatarse','phalanges_pied'])]
W={'Processus mastoïde':('Mastoid process','الناتئ الخشائي'),'Processus zygomatique':('Zygomatic process','الناتئ الوجني'),'Grande aile':('Greater wing','الجناح الكبير'),'Processus ptérygoïde':('Pterygoid process','الناتئ الجناحي'),'Condyle':('Condyle','اللقمة'),'Branche':('Ramus','الفرع'),'Corps':('Body','الجسم'),'Cervicales, C1 à C7':('Cervical, C1 to C7','العنقية، C1 إلى C7'),'Thoraciques, T1 à T12':('Thoracic, T1 to T12','الصدرية، T1 إلى T12'),'Lombaires, L1 à L5':('Lumbar, L1 to L5','القطنية، L1 إلى L5'),'Sacrum':('Sacrum','العجز'),'Coccyx':('Coccyx','العصعص'),'C1, atlas':('C1, atlas','C1، الفهقة'),'C2, axis':('C2, axis','C2، المحور'),"Dent de l'axis":('Dens of the axis','سن المحور'),'Atlas':('Atlas','الفهقة'),'Axis':('Axis','المحور'),'Processus épineux':('Spinous process','الناتئ الشوكي'),'Corps vertébral':('Vertebral body','جسم الفقرة'),'Promontoire':('Promontory','الطنف'),'Aile du sacrum':('Ala of sacrum','جناح العجز'),'Manubrium':('Manubrium','القبضة'),'Processus xiphoïde':('Xiphoid process','الناتئ الرهابي'),'Vraies côtes, 1 à 7':('True ribs, 1 to 7','الأضلاع الحقيقية، 1 إلى 7'),'Fausses côtes, 8 à 10':('False ribs, 8 to 10','الأضلاع الكاذبة، 8 إلى 10'),'Côtes flottantes, 11 et 12':('Floating ribs, 11 and 12','الأضلاع العائمة، 11 و12'),'Extrémité sternale':('Sternal end','الطرف القصي'),'Extrémité acromiale':('Acromial end','الطرف الأخرمي'),'Acromion':('Acromion','الأخرم'),'Angle inférieur':('Inferior angle','الزاوية السفلية'),'Épine':('Spine','الشوكة'),'Tête':('Head','الرأس'),'Diaphyse':('Shaft','جسم العظم'),'Trochlée':('Trochlea','البكرة'),'Capitulum':('Capitulum','الرؤيس'),'Olécrane':('Olecranon','الزج'),'Processus styloïde':('Styloid process','الناتئ الإبري'),'Proximales, 5':('Proximal, 5','القريبة، 5'),'Moyennes, 4':('Middle, 4','الوسطى، 4'),'Distales, 5':('Distal, 5','البعيدة، 5'),'Ilion':('Ilium','الحرقفة'),'Ischion':('Ischium','الإسك'),'Pubis':('Pubis','العانة'),'Grand trochanter':('Greater trochanter','المدور الكبير'),'Condyle latéral':('Lateral condyle','اللقمة الوحشية'),'Condyle médial':('Medial condyle','اللقمة الإنسية'),'Base':('Base','القاعدة'),'Apex':('Apex','القمة'),'Plateau tibial':('Tibial plateau','هضبة الظنبوب'),'Malléole médiale':('Medial malleolus','الكعب الإنسي'),'Malléole latérale':('Lateral malleolus','الكعب الوحشي')}
strip=lambda s,*w:s
for p in P.values(): W.setdefault(p[0],(p[2],p[3]))
def lab(t): return [t,t,t] if re.fullmatch(r'[CTL]\d+|I{1,3}|IV|V',t) else [t,*W[t]]
srgb=lambda c:[round((.42+.58*v**(1/2.2)),3) for v in c]
topics=[]; ent=[]
for r,(rid,rn,ids) in enumerate(REG):
    for t in ids:
        g=G['topics'][t]; tw=[x for k in g['act'] for x in twin(k)]
        if t=='cotes': tw+=[k for k in keys if 'cartilage' in names[k][1]]
        if t=='rachis': tw+=[k for k in keys if 'disc' in names[k][1] and k not in g['act']]
        sp=next(s for s in spec.S if s['id']==t); so=[q for k,v in sp['ctx'].items() if v>=.99 for q in ({'FJ3393':['SAC','CCX'],'FJ3152':['ILI','ISC','PUB'],'FJ3288':['ILL','ISL','PUL']}.get(k,[k])) if q in names]
        topics.append(dict(id=t,r=r,act=g['act'],tw=tw,so=so,az=g['az'],el=g['el'],L=[dict(t=lab(m['t']),k=m['k'],p=m['p'],c=srgb(m['c']) if m['c'] else None) for m in g['marks']],G=[[ks,c] for _,ks,c in g['groups']],x={l:T[t][l] for l in LG}))
        ent.append(dict(t=t,r=r,n=[T[t][l][0] for l in LG],k=g['act'],a=g['act']+tw,whole=1))
        if t in('sternum','carpe','coxal','tarse','atlas'):
            for n,ks,_ in g['groups']: nm=lab(n); nm=['Corps du sternum','Body of sternum','جسم القص'] if n=='Corps' else nm; ent.append(dict(t=t,r=r,n=nm,k=ks,a=ks+[x for k in ks for x in twin(k)],whole=0))
blob=open(R+'/geo.bin','rb').read(); data=dict(obj=[dict(o,n=names[o['k']]) for o in G['obj']],topics=topics,ent=ent,reg=[dict(id=a,n=b,c=spec.C[i],s=srgb(spec.C[i])) for i,(a,b,_) in enumerate(REG)])
# ---- real x-rays: rx/rx.json + rx/<id>.webp (full) + rx/<id>_t.webp (thumbnail)
RXJ=json.load(open(R+'/rx/rx.json',encoding='utf8')) if os.path.exists(R+'/rx/rx.json') else []; uri=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
tids={t['id'] for t in topics}; enames={(e['t'],e['n'][0]) for e in ent}
for r in RXJ:
    assert r['by'] and r['lic'],('missing credit',r['id'])
    r['th']=uri(f"{R}/rx/{r['id']}_t.webp"); r['src']=f"rx/{r['id']}.webp"
    for q in r['p']:
        t,_,n=q[0].partition(':'); assert t in tids and (not n or (t,n) in enames),(r['id'],q)
        assert 0<q[1]<100 and 0<q[2]<100,(r['id'],q)
app=open(R+'/app.html',encoding='utf8').read(); g64=base64.b64encode(gzip.compress(blob,9)).decode(); SITE=R+'/../..'
def page(out,rx):
    js=json.dumps(dict(data,rx=rx),ensure_ascii=False,separators=(',',':')).replace('</','<\\/'); open(out,'w',encoding='utf8').write(app.replace('/*DATA*/null',js).replace('/*GEO*/',g64))
out=SITE+'/index.html'; page(out,RXJ)                      # online: large x-rays load when opened
os.makedirs(SITE+'/rx',exist_ok=True)
for r in RXJ: open(f"{SITE}/{r['src']}",'wb').write(open(f"{R}/{r['src']}",'rb').read())
OFF=SITE+'/../Osteologie_Etude.html'                       # offline: one file with everything inside
if len(sys.argv)>1 and sys.argv[1]=='offline': page(OFF,[dict(r,src=uri(f"{R}/{r['src']}")) for r in RXJ]); print('offline',os.path.getsize(OFF)//1024,'KB')
left=[names[k][0] for k in keys if not any(k in t['act']+t['tw'] for t in topics)]
print('page',os.path.getsize(out)//1024,'KB; topics',len(topics),'quiz items',len(ent),'; bones outside the topics:',sorted(set(left))); print('no twin:',[t['id'] for t in topics if not t['tw']])

# Fragmentos SVG: plano de la planta, mapa de instalaciones, cuenca y muestras del 25 de noviembre
import json,math,re
from maps import geo,simp,path,SX,PX,F,G,P
D=json.load(open('data.json'))
g=lambda d:[tuple(map(float,p.split())) for p in d[1:].split('L')]
dd=lambda Q:'M'+'L'.join('%g %g'%(round(x,1),round(y,1)) for x,y in Q)
# ---------- plano de la planta. 1 unidad = 1,6 m. Equipos de la planta separados para que se distingan
T_=lambda e,n:((e-374760)/1.6,(6329010-n)/1.6)
poly=lambda n,e=3:path(geo(n),T_,e,True)
DOL='M196 -4L205 56L225 188L269 269L326 338L357 448L378 574'; RIO='L357 448L378 574'
def ah(d,c):
    p=[tuple(map(float,q.split())) for q in re.findall(r'[-\d.]+ [-\d.]+',d)]; (a,b),(x,y)=p[-2:]; t=math.degrees(math.atan2(y-b,x-a))
    return f'<path class="ah" transform="translate({x:g} {y:g}) rotate({t:.0f})" d="M-10 -15L15 0L-10 15z"/>'
# flujos: clave, color, trazo, flecha
FL=[('melt','li','M902 14V66M948 14V66M994 14V66',0),('by','li','M1044 372L800 408L560 446L366 484',1),
('dp','ac','M880 142L812 140',1),('ps','ac','M640 182L566 214L480 214L434 202',1),('sr','ac','M372 140L330 112',0),('rd','ac','M314 92L314 52L862 52',1),
('rn','ac','M306 118L306 240',1),('pi','ac','M642 170L596 158L548 116',1),
('nc','ne','M322 276L406 291',1),('cs','ne','M460 284L530 240L530 124',1),('eb','ne','M531 92L542 6',1),('cy','gr','M420 314L392 346L16 346',1),
('pw','ac','M690 194L640 256L566 270',1),('wr','ac','M544 278L415 348L346 412'+RIO,0),('do','ne',DOL,0),('nr','ne','M300 294L300 332L346 412'+RIO,0),('pc','ac','M738 182L796 330L728 470L696 552',1)]
def fl(k,c,d,a): return f'<g data-f="{k}" class="fw c-{c}"><path class="b" d="{d}"/><path class="m" d="{d}"/>{ah(d,c) if a else ""}</g>'
L=lambda x,y,t,a='start',b='':f'<text x="{x}" y="{y}" text-anchor="{a}">{t}'+(f'<tspan x="{x}" dy="1.05em">{b}</tspan>' if b else '')+'</text>'
N=lambda k,s:f'<g data-n="{k}">{s}</g>'
X=lambda k,x,y:f'<g class="xx" data-x="{k}" transform="translate({x} {y})"><circle r="17"/><text text-anchor="middle" y="8"></text></g>'
plan=(f'<path class="w" d="{DOL}"/><path class="w s" d="M804 146L710 199L647 260L548 284L415 348L346 412"/>'
+N('bot','<path class="sh dump" d="M1044 -4H812L806 40L826 90L840 140L868 196L920 250L990 292L1044 306z"/><path class="ct" d="M1044 44L920 48L880 92L892 150L940 206L1044 246M1044 96L960 98L934 128L950 168L1044 200"/>'+L(1030,172,'Botadero','end'))
+'<g class="fs_">'+''.join(fl(*q) for q in FL)+'</g>'
+N('pis',f'<path class="sh po" d="{poly("Piscina PLS San Francisco 3")}"/><path class="sh po" d="{poly("Piscina PLS San Francisco 2")}"/>'+L(722,104,'Piscinas<tspan class="nv"></tspan>'))
+N('ccf','<circle class="sh ho" cx="572" cy="229" r="11"/>'+'<g class="ho">'+L(590,232,'Cámara colectora')+'</g>')
+N('cat',f'<path class="sh ed" d="{poly("Planta de Catodos")}"/>'+L(414,92,'Planta de','middle','cátodos'))
+N('bom','<circle class="sh" cx="314" cy="102" r="12"/><circle class="sh" cx="314" cy="102" r="4"/>'+L(296,96,'Bombas','end','de refino'))
+N('imp','<circle class="sh" cx="530" cy="106" r="12"/><circle class="sh" cx="530" cy="106" r="4"/>'+L(552,90,'Bombeo','start','al embalse'))
+N('cla','<circle class="sh ta" cx="436" cy="296" r="24"/><path class="ct2" d="M436 296L452 278M436 296L436 319M436 296L414 289"/>'+L(452,378,'Clarificador'))
+N('rea','<circle class="sh ta" cx="300" cy="258" r="12"/><circle class="sh ta" cx="306" cy="280" r="12"/>'+L(280,262,'Reactor','end','y cal'))
+N('cut',f'<path class="sh wal" d="{poly("Muro cutoff",1)}"/>'+L(574,314,'Muro Cut Off'))
+N('emb',L(560,33,'Al Embalse Los Bronces'))+N('tor',L(8,380,'A Las Tórtolas'))+N('per',L(724,520,'Al tranque','start','Pérez Caldera'))
+N('mac',L(1034,438,'Canal Los Machos','end'))+N('dol',L(8,34,'Estero Dolores'))+N('rio',f'<path class="hit" d="M346 412{RIO}"/>'+L(340,470,'Río San Francisco','end'))+N('san',L(340,548,'Toma San Enrique','end'))
+X('bom',320,148)+X('cal',318,274)+X('canaleta',364,284)+X('tubo',530,190)+X('cono',404,334)+X('str',262,346)+X('mac',640,437))
PLAN=f'<svg class="plan" viewBox="0 0 1040 570" role="img" aria-label="Plano de la planta con el botadero, las piscinas, la planta de cátodos, las bombas, el reactor, el clarificador, el muro Cut Off y el río">{plan}</svg>'
# ---------- mapa de instalaciones
pit="M480 370L470 340L484 306L498 278L520 258L545 238L576 227L600 233L612 252L606 288L634 312L640 345L630 378L612 402L598 428L572 443L546 430L520 412L502 414L492 392z"
dump="M287 499L289 486L300 474L330 466L348 450L372 432L400 417L424 398L452 379L480 370L492 392L502 414L498 430L480 448L452 470L432 484L404 497L372 512L340 513L310 508z"
plo=path(geo('Estero del Plomo'),SX,40); do=path([p for p in geo('Estero Dolores',1) if 6329720<p[1]<6333600]+[(375685,6329694)],SX,40); inv=path([p for p in geo('Estero Dolores - Involucrado')][::-1],SX,30)
pc1=path(geo('Embalse',1),SX,20,True)
W=lambda d,c='#4d9fea':f'<g class="rw"><path class="h" d="{d}"/><path class="r" d="{d}" style="stroke:{c}"/><path class="f" d="{d}"/></g>'
Q=lambda d,c,l:f'<g class="ly" data-k="{l}"><path class="hh" d="{d}"/><path class="rr" d="{d}" style="stroke:{c}"/><path class="mm" d="{d}"/></g>'
K=lambda l,s:f'<g class="kk" data-k="{l}">{s}</g>'
T=lambda x,y,s,c='',a='middle':f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}">{s}</text>'
AC,NE,LI,GY,RO='#12b5a4','#e29a24','#2f8df0','#ded6c6','#ff4a33'
elb='M243 500L238 478L250 456L268 437L306 422L330 392L356 363L398 352L440 356L484 352'
T2=lambda x,y,a,b,h='start':f'<text x="{x}" y="{y}" text-anchor="{h}">{a}<tspan x="{x}" dy="1.15em">{b}</tspan></text>'
MAC='M448.5 474.3L433 480L404 500L372 517L330 522L290 526L242 530'
LOOP='M484 396L452 424L392 462L330 486L286 499L270 505L246 503'; LOOP2='M243 497L262 474L320 456L380 416L440 376L470 372'
RI='M236 512L241 526L243.2 566.7L238 585L232 600L227 622L222 645L219.8 671.6'
fac=(f'<image href="img/site.jpg" width="900" height="823"/><g class="base">{W(plo)}{W(do)}{W(inv,LI)}</g><rect class="dim" x="0" y="0" width="900" height="823"/>'
+K('ac li',f'<path class="mk" d="{dump}"/><path class="mn" d="{dump}"/>')+K('',f'<path class="mk" d="{pit}"/><path class="mn" d="{pit}"/>')+K('ac',f'<path class="mk" d="{pc1}"/><path class="mn" d="{pc1}"/>')
+K('ne','<ellipse class="el" cx="501" cy="350" rx="17" ry="14"/>')
+Q(LOOP,AC,'ac')+Q(LOOP2,AC,'ac')+Q('M240 508L239 560L236 610L234 676',AC,'ac')
+Q(elb,NE,'ne')+Q('M240 508L150 512L10 500',GY,'ne')+Q(MAC,LI,'li')+Q(RI,RO,'ro')+Q('M356 363L330 392L306 422L261.2 443.6L243 462L233 490L236 512',RO,'ro')
+f'<g class="ly" data-k="li"><circle cx="448.5" cy="474.3" r="6"/></g>'
+'<rect class="bx" x="226" y="484" width="72" height="50"/>'
+K('',T(560,322,'Rajo','my'))+K('ac li',T(392,452,'Botadero','my'))+K('ne',T2(524,349,'Embalse','Los Bronces'))+K('li','<circle class="cm_" cx="448.5" cy="474.3" r="8"/>'+T2(470,482,'Canal','Los Machos'))
+K('ac',T2(250,702,'Tranque','Pérez Caldera'))+K('ac ne li ro',T2(218,472,'Planta y','piscinas','end'))+K('li ro',T2(250,600,'Río San','Francisco'))
+K('',T(246,318,'Estero El Plomo','o','end'))+K('ro',T(372,300,'Estero Dolores','o','start'))+K('ne',T(30,488,'A Las Tórtolas','o','start'))+K('',T(700,430,'Mina Andina,','o')+T(700,446,'de Codelco','o'))
+'<g class="o"><path d="M40 736v9h122v-9" fill="none" stroke="#fff" stroke-width="7"/><path d="M40 736v9h122v-9" fill="none" stroke="#10211f" stroke-width="3"/>'+T(101,728,'2 km')+'</g>')
CAP=[('no','Nombres','','','Estos son los nombres que usa el resto de la página. El recuadro amplía la planta.'),
('ac','Líquido ácido','dp ps sr rd pc','bot pis cat bom per','Baja por el botadero hasta las piscinas y la planta de cátodos, y las bombas lo devuelven arriba. En emergencia, una canaleta lo lleva al tranque Pérez Caldera.'),
('ne','Agua tratada y yeso','rn nc cs eb cy','rea cla imp emb tor','Lo que sobra se trata con cal. El agua se bombea por dos tuberías al Embalse Los Bronces, junto al rajo. La pulpa de yeso va al tranque Las Tórtolas, 37 km al oeste {{k:tor}}.'),
('li','Deshielo limpio','melt by','bot mac rio','El canal Los Machos toma el agua de una quebrada antes de que toque el botadero y la lleva al río San Francisco {{ifa:76:e}}. Una parte quedó bajo la roca y se obstruyó, y esa agua entró al botadero {{ifa:76:e}}.'),
('ro','Llegada al río','wr nr do','cut rea dol rio san','Tres entradas. El líquido ácido superó el muro Cut Off el 25 de noviembre y el 19 de diciembre. El tratado bajó por una zanja desde la planta, del 27 de noviembre al 6 de diciembre. Las fugas de las tuberías llegaron por el estero Dolores.')]
FAC=('<figure style="margin-top:0" id="donde"><h4>Dónde está cada instalación</h4>'
'<div class="ctl" id="facb" role="group" aria-label="Qué mostrar en el mapa">'+''.join(f'<button class="b k-{k}" data-l="{k}" data-fl="{f}" data-no="{o}" aria-pressed="{"true" if i==0 else "false"}">{n}</button>' for i,(k,n,f,o,_) in enumerate(CAP))+'</div>'
'<div class="cap" id="facc" aria-live="polite">'+''.join(f'<div{" class=on" if i==0 else ""}><p>{t}</p></div>' for i,(*_,t) in enumerate(CAP))+'</div>'
'<div class="fac" id="fac" data-l="no"><svg class="map site" id="m2" viewBox="20 196 730 564" role="img" aria-label="Imagen satelital de la mina con el rajo, el Embalse Los Bronces, el botadero, la planta, el canal Los Machos, el estero Dolores, el río San Francisco y el tranque Pérez Caldera">'+fac+'</svg>'
'<div class="ins"><h5>Planta y piscinas</h5><div data-plan></div></div></div>'
'<p class="src">Sentinel-2, 28 de noviembre {{oli::m}}. Posiciones, piscinas, tranque y cauces: coordenadas y mapa digital de la empresa {{i12:2:e}} {{mut:5:e}}. Contornos del rajo y del botadero trazados sobre la imagen. Tuberías y canales: trazado esquemático. En el recuadro, los equipos de la planta están más separados que en la realidad. La posición del Embalse Los Bronces se leyó en la imagen, porque ningún documento revisado publica sus coordenadas.</p></figure>')
# ---------- recorrido del líquido en cinco momentos
# título, flujos, nodos, fallas en orden, detenidos, con líquido ácido, menores, nivel, texto, lista de fallas
ST=[('Sin deshielo','dp ps sr rd','bot pis cat bom','','','','','20 %','<b>Sin deshielo no sobra líquido.</b> El PLS pasa por las piscinas y la planta de cátodos, y vuelve al botadero como refino. La planta de neutralización no opera {{sma:24:e}}.',[]),
('Con deshielo, como se diseñó','dp ps sr rd melt by rn nc cs eb cy','bot pis cat bom rea cla imp emb tor mac','','','','','','<b>El deshielo suma agua y el exceso se trata.</b> Pasa por el reactor con cal y el clarificador. El agua va al Embalse Los Bronces y la pulpa de yeso a Las Tórtolas {{sma:3,4,21:a}}. Nada sale hacia el río.',[]),
('25 nov','melt dp pw wr pc rn nc cs eb cy','bot pis bom rea cla imp cut rio per emb tor','bom cal','rd','nc cs eb cy','','98 %','<b>El PLS no puede volver al botadero.</b> Llena las piscinas, supera el muro Cut Off y baja al río {{sma:13:e}}. A la planta de neutralización sigue entrando líquido sin cal suficiente, durante 14 horas {{i12:3:e}}.',['Bombas de refino, detenidas por la falla eléctrica','Cal, sin preparar por falta de aire comprimido']),
('27 nov a 6 dic','dp ps sr rd melt rn nr pc pi eb','bot pis cat bom rea cla imp rio per mac emb tor','cono tubo canaleta mac','nc cs cy by','eb','pi eb','97 %','<b>El líquido tratado sale directo del reactor al río.</b> El 4 de diciembre eran 596 L/s {{bal:17:e}}. El clarificador estuvo vacío del 3 al 5, para repararlo {{i12:5:e}}. Al embalse solo llegaban 67 L/s de PLS de las piscinas y 36 de agua tratada {{bal:17:e}}.',['Cono que descarga el yeso, roto el 26 de noviembre','Tubería de agua tratada al bombeo, rota el 27','Canaleta de entrada al clarificador, rota el 29','Canal Los Machos, obstruido']),
('19 dic','dp ps sr rd melt pw wr pc pi eb','bot pis cat bom rea cla imp cut rio per tor mac emb','cal str mac','rn nc cs cy by','eb','pi eb','94 y 97 %','<b>Sin cal no hay tratamiento.</b> El PLS llena el muro Cut Off y seis diques, y llega al río {{mut:7,13:e}}. Es el mismo camino del 25 de noviembre, durante 48 horas.',['Bomba que lleva cal al reactor, con el impulsor dañado','Tubería a Las Tórtolas, obstruida','Canal Los Machos, obstruido'])]
FLU=('<figure id="flu"><h4>Por dónde circuló el líquido</h4>'
'<div class="ctl" id="pfb" role="group" aria-label="Momento">'+''.join(f'<button class="b" data-fl="{f}" data-no="{n}" data-x="{x}" data-st="{st}" data-ac="{ac}" data-lo="{lo}" data-nv="{nv}" aria-pressed="{"true" if i==0 else "false"}">{t}</button>' for i,(t,f,n,x,st,ac,lo,nv,_,_f) in enumerate(ST))+'</div>'
'<div class="cap" id="pfc" aria-live="polite">'+''.join(f'<div{" class=on" if i==0 else ""}><p>{s[8]}</p>'+('<ol class="fa_">'+''.join(f'<li><span>{q}</span></li>' for q in s[9])+'</ol>' if s[9] else '')+'</div>' for i,s in enumerate(ST))+'</div>'
'<div class="flu" data-plan></div>'
'<div class="key"><span style="--c:var(--ac)">Ácido</span><span style="--c:var(--ne)">Tratado con cal</span><span style="--c:var(--li)">Deshielo</span><span style="--c:var(--gr)">Yeso</span><span class="ks">Detenido o casi detenido</span><span class="kx">Falla</span></div>'
'<p class="src">Flujos: cargos {{sma:3,4:a}} y balance de la empresa {{bal:16,17:e}}. Fallas: {{i12:3,4,5:e}} {{mut:7,13:e}}. Nivel de las piscinas: {{balx::m}} {{i12:27:e}}. Dibujado sobre el mapa digital de la empresa {{i12:2:e}}, con los equipos más separados que en la realidad y tuberías esquemáticas.</p></figure>')
# ---------- mapas de las definiciones
hl=lambda k,s:f'<g data-g="{k}">{s}</g>'
def mini(vb,img,w,h,body,lab): return f'<svg class="map mini" viewBox="{vb}" role="img"><image href="img/{img}" width="{w}" height="{h}"/>{body}</svg>'
ring=lambda x,y:f'<circle class="rg" cx="{x:.0f}" cy="{y:.0f}" r="10"/>'
tl=lambda x,y,t,a='start':f'<text class="gl_" x="{x:.0f}" y="{y:.0f}" text-anchor="{a}">{t}</text>'
hp=lambda d:f'<path class="hh" d="{d}"/><path class="rr" d="{d}"/>'
MINA=mini('60 215 660 540','site.jpg',900,823,f'<path class="ri" d="{inv}"/><path class="ri" d="{do}"/><rect class="dim" x="0" y="0" width="900" height="823"/>'
+tl(240,560,'Planta','end').replace('gl_','cx_')+'<circle class="cp" cx="248" cy="510" r="7"/>'+tl(560,322,'Rajo','middle').replace('gl_','cx_')
+hl('bot',f'<path class="ho_" d="{dump}"/>'+tl(400,452,'Botadero','middle'))+hl('emb',ring(501,350)+tl(484,300,'Embalse','middle'))+hl('per',f'<path class="ho_" d="{pc1}"/>'+tl(262,690,'Pérez Caldera'))
+hl('mac',hp(MAC)+tl(330,570,'Canal Los Machos'))+hl('dol',hp(do)+hp('M261.2 443.6L243 462L233 490L236 512')+tl(400,290,'Estero Dolores'))+hl('tun',hp(elb)+tl(300,340,'Tuberías al embalse'))+hl('vto',ring(243.2,566.7)+tl(268,575,'VTO'))+hl('tra',ring(*SX(375379,6328125))+tl(268,552,'Trampa de Piedra'))+hl('plo',hp(plo)+tl(230,300,'El Plomo','end'))+hl('val',ring(*SX(375338,6326575))+tl(268,640,'Quebrada Valenzuela'))+hl('sfr',hp('M236 512L241 526L243.2 566.7L238 585L232 600L227 622L222 645L219.8 671.6L216 700L212 760')+tl(262,620,'Río San Francisco')),'')
u=lambda x,y:(x,y)
ALTA=mini('190 230 900 960','upper.jpg',1250,1320,f'<path class="ri" d="{D["U"]["yl"]}"/><path class="ri" d="{D["U"]["sf"]}"/><path class="ri" d="{D["U"]["mp"]}"/><rect class="dim" x="0" y="0" width="1250" height="1320"/>'
+'<circle class="cp" cx="758" cy="292" r="8"/>'+tl(790,304,'Mina').replace('gl_','cx_')+tl(215,1010,'Santiago').replace('gl_','cx_')
+hl('pma',ring(733,606)+tl(700,616,'Paso Marchant','end'))+hl('alm',ring(357,1133)+tl(400,1095,'Los Almendros'))+hl('pse',ring(274,1101)+tl(320,1070,'San Enrique'))+hl('yer',hp(D['U']['yl'])+tl(800,900,'Yerba Loca'))+hl('sfr',hp(D['U']['sf'])+tl(700,700,'Río San Francisco','end'))+hl('map',hp(D['U']['mp'])+tl(420,1090,'Río Mapocho'))+hl('mol',hp(D['U']['mo'])+tl(1060,1130,'Río Molina','end')),'')
E=lambda s:s
# ---------- cuenca, de la mina al mar
CX=lambda lo,la:((lo+71.66)/1.46*1500,(-33.09-la)/.77*949)
from maps import B
def up(x,y): return CX(*B(375364+(x-758.6)*25.707,6328347-(y-292)*25.705))
lw=lambda x,y:CX(x/1182*1.3-71.7,-33.3-y/547*.6)
thin=lambda Q,n:[p for i,p in enumerate(Q) if i%n==0 or i==len(Q)-1]
sf=thin([up(*p) for p in g(D['U']['sf'])],3); mo=thin([up(*p) for p in g(D['U']['mo'])],3); yl=thin([up(*p) for p in g(D['U']['yl'])],3); mpu=[up(*p) for p in g(D['U']['mp'])]
low=[lw(q[0],q[1]) for q in D['line']]; k=min(range(len(mpu)),key=lambda i:math.dist(mpu[i],low[0])); mp=thin(mpu[:k+1],3)+low
dgasf=CX(-70.3572,-33.3086); mina=CX(*B(375364,6328347)); la=low[0]; rin=lw(797,185); cab=lw(255,443); mar=lw(66,286); pse=CX(*B(362912,6307541)); jm=lw(616,377)
if __name__=='__main__': print(dict(dgasf=dgasf,mina=mina,la=la,rin=rin,cab=cab,mar=mar,pse=pse,jm=jm),len(mp),k)
# río Maipo, trazado a mano sobre la imagen hasta la junta
mai=[(600+x/2,560+y/2) for x,y in [(1380,95),(1300,85),(1240,118),(1180,150),(1060,185),(1010,218),(960,235),(870,258),(780,295),(735,345),(690,378),(640,405),(595,435),(560,475),(520,520),(500,550),(465,590),(430,618),(390,638),(345,610),(305,540),(300,490),(318,440),(220,425)]]+[jm]
C=lambda p,q,c='':f'<circle class="q {c}" cx="{p[0]:.0f}" cy="{p[1]:.0f}" style="--q:{math.sqrt(q):.2f}"/>'
Wv=lambda Q,c='#4d9fea',w='':f'<path class="h {w}" d="{dd(Q)}"/><path class="r {w}" d="{dd(Q)}" style="stroke:{c}"/>'
def lab(p,dx,dy,a,l1,l2,s1=None):
    x,y=p[0]+dx,p[1]+dy; s1=s1 or l1
    return f'<text class="o" x="{x:.0f}" y="{y:.0f}" text-anchor="{a}">{l1}<tspan class="big" x="{x:.0f}" dy="1.25em">{l2}</tspan></text>'
CUE=('<image href="img/cuenca.jpg" width="1500" height="949"/><path class="void" d="M-2 -2H1076L1072 261H-2zM1293 446H1502V951H1293z"/>'
+Wv(yl)+Wv(mo)+Wv(mai)+Wv(sf,'#1f7fe0')+Wv(mp,'#1f7fe0')+f'<path class="f" d="{dd(sf)}"/><path class="f" d="{dd(mp)}"/>'
+C(dgasf,3.6)+C(la,18.0)+C(rin,26.6)+C(cab,200)
+f'<circle class="pt" cx="{mina[0]:.0f}" cy="{mina[1]:.0f}" r="6"/><circle class="pt" cx="{pse[0]:.0f}" cy="{pse[1]:.0f}" r="6"/>')
def tx(x,y,t,a='start',c='',b=None): return f'<text class="{c}" x="{x:.0f}" y="{y:.0f}" text-anchor="{a}">{t}'+(f'<tspan class="qn" x="{x:.0f}" dy="1.2em">{b}</tspan>' if b else '')+'</text>'
CUE+=(tx(mina[0]-14,mina[1]-12,'Mina Los Bronces','end','o')+tx(mina[0]-14,mina[1]-8,'Mina','end','p')
+tx(dgasf[0]-20,dgasf[1]-30,'Río San Francisco','end','o','3,6 m³/s')+tx(dgasf[0]-26,dgasf[1]+2,'3,6','end','p')
+tx(la[0]+6,la[1]+74,'Mapocho en Los Almendros','middle','o','18 m³/s')+tx(la[0]+20,la[1]+92,'18','middle','p')
+tx(pse[0]-8,pse[1]-26,'Toma San Enrique','end','o')
+tx(rin[0]-34,rin[1]-10,'Mapocho en Rinconada','end','o','26,6 m³/s')+tx(rin[0]-54,rin[1]+20,'26,6','end','p')
+tx(cab[0],cab[1]-92,'Maipo en Cabimbao','middle','o','200 m³/s')+tx(cab[0],cab[1]+22,'200','middle','p')
+tx(985,770,'Río Maipo','start','o')+tx(960,790,'Maipo','start','p')+tx(1000,470,'Santiago','middle','o')+tx(1052,474,'Santiago','middle','p')+tx(mar[0]+16,mar[1]-34,'Mar','start')
+tx(1488,yl[0][1]-14,'Yerba Loca','end','o')+tx(1488,mo[len(mo)//2][1]-14,'Río Molina','end','o')
+'<g><path d="M480 890v10h206v-10" fill="none" stroke="#fff" stroke-width="8"/><path d="M480 890v10h206v-10" fill="none" stroke="#10211f" stroke-width="3.5"/>'+tx(583,876,'20 km','middle')+'</g>')
tor=CX(*B(338221,6332699))
REG=mini('760 -90 760 560','cuenca.jpg',1500,949,'<path class="void" d="M-2 -200H1502V-2H1076L1072 261H-2zM1293 446H1502V951H1293z"/>'+f'<path class="ri" d="{dd(sf)}"/><path class="ri" d="{dd(mp)}"/><rect class="dim" x="0" y="-200" width="1500" height="1149"/>'
+f'<circle class="cp" cx="{mina[0]:.0f}" cy="{mina[1]:.0f}" r="8"/>'+tl(mina[0]-24,mina[1]+66,'Mina','middle').replace('gl_','cx_')+tl(1010,470,'Santiago','middle').replace('gl_','cx_')+hl('tor',ring(*tor)+tl(tor[0]+30,tor[1]-22,'Las Tórtolas')),'')
CUEN=('<figure class="cuf"><div class="cuh"><h4>El caudal crece río abajo y diluye la descarga</h4><p class="sb">Área del círculo proporcional al caudal, en m³/s. Medias de diciembre. Un metro cúbico son 1.000 litros.</p></div>'
'<svg class="map" id="mc" viewBox="0 0 1500 930" role="img" aria-label="Mapa desde la mina hasta el mar. Caudal: 3,6 metros cúbicos por segundo en el río San Francisco, 18 en el Mapocho en Los Almendros, 26,6 en Rinconada y 200 en el Maipo en Cabimbao">'+CUE+'</svg>'
'<p>El 5 de diciembre la mina descargaba 648 L/s. Eso era 18 % del San Francisco {{k:p18}} y 3,8 % del Mapocho en Los Almendros {{k:frac}}. La toma de agua potable San Enrique está 32 km bajo la descarga {{k:dist}}.</p>'
'<p class="src">Estaciones de la DGA. San Francisco y Los Almendros: media del 3 al 6 de diciembre. Rinconada: 15 al 23 {{oli::m}}. Imágenes Sentinel-2, cauces de OpenStreetMap {{oli::x}}. Yerba Loca y Maipo trazados sobre la imagen.</p></figure>')
# ---------- muestras del 25 de noviembre
S=[('Cerca de la mina','km 0,7',(759.6,318.1),1.2,65.1,-1),('Paso Marchant','km 8',(733.3,605.8),1.2,90.5,-1),('Antes de Yerba Loca','km 19',(668.9,1002.3),1.0,60.8,-1),('Estero Yerba Loca, sin aporte de la mina','',(668.5,1016),.5,.6,1)]
ylp=g(D['U']['yl']); pyl=ylp[len(ylp)*3//5]; S[3]=S[3][:2]+(pyl,)+S[3][3:]
nn=lambda v:str(v).replace('.',',')
def smp(n,km,p,a,b,d):
    r=lambda v:f'--q:{math.sqrt(v):.2f}'; x=p[0]+d*(74 if d<0 else 26); an='end' if d<0 else 'start'
    t=lambda c,s:f'<text class="{c}" x="{x:.0f}" y="{p[1]-6:.0f}" text-anchor="{an}">{s}<tspan class="big" x="{x:.0f}" dy="1.2em">{nn(a)} <tspan class="fl2">a</tspan> {nn(b)}</tspan></text>'
    return f'<circle class="q ro" cx="{p[0]:.0f}" cy="{p[1]:.0f}" style="{r(b)}"/><circle class="q an" cx="{p[0]:.0f}" cy="{p[1]:.0f}" style="{r(a)}"/>'+t('o',n+(f', {km}' if km else ''))+t('p',{'Cerca de la mina':'Km 0,7','Paso Marchant':'Km 8','Antes de Yerba Loca':'Km 19'}.get(n,'Yerba Loca'))
EP1=('<figure><h4>El 25 de noviembre el río subió de 1 a 90 mg/L de manganeso</h4><p class="sb">Manganeso, mg/L: promedio del 21 al 24 de noviembre y muestra del 25. Área del círculo proporcional a la concentración.</p>'
'<svg class="map" id="ms" viewBox="0 240 1250 850" role="img" aria-label="Mapa de las muestras. Manganeso a 0,7 km de la mina de 1,2 a 65,1 miligramos por litro, en Paso Marchant de 1,2 a 90,5, antes de Yerba Loca de 1,0 a 60,8, y en el estero Yerba Loca de 0,5 a 0,6"><image href="img/upper.jpg" width="1250" height="1320"/>'
+f'<path class="h" d="{D["U"]["yl"]}"/><path class="r" d="{D["U"]["yl"]}" style="stroke:#4d9fea"/><path class="h" d="{D["U"]["sf"]}"/><path class="r" d="{D["U"]["sf"]}" style="stroke:#1f7fe0"/><path class="f" d="{D["U"]["sf"]}"/>'
+''.join(smp(*s) for s in S)+T(790,286,'Mina Los Bronces','','start')
+'<g><path d="M960 1050v9h194.5v-9" fill="none" stroke="#fff" stroke-width="6"/><path d="M960 1050v9h194.5v-9" fill="none" stroke="#10211f" stroke-width="2.6"/>'+T(1057,1036,'5 km')+'</g></svg>'
'<p>El Yerba Loca no recibe aportes de la mina y no cambió. En los otros tres puntos el líquido ácido era 5,8 a 8,3 % del agua del río {{efe:23:e}}. Las muestras se tomaron después del máximo.</p>'
'<p class="src">Muestras {{efe:29:m}}. Imagen Sentinel-2 y cauces {{oli::x}}.</p>'
'<details class="dt"><summary>Ver manganeso, cobre y fracción de PLS</summary><div class="scroll">TAB</div></details></figure>')
if __name__=='__main__':
    print({k:len(v) for k,v in dict(PLAN=PLAN,FAC=FAC,FLU=FLU,CUEN=CUEN,EP1=EP1,MINA=MINA,ALTA=ALTA,REG=REG).items()})

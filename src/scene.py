import random,math
random.seed(7)
o=[]; A=o.append
def P(d,**k): return '<path d="%s"%s/>'%(d,at(k))
def at(k): return ''.join(' %s="%s"'%(a.rstrip('_').replace('_','-'),v) for a,v in k.items())
def R(x,y,w,h,**k): return '<rect x="%g" y="%g" width="%g" height="%g"%s/>'%(x,y,w,h,at(k))
def E(x,y,a,b,**k): return '<ellipse cx="%g" cy="%g" rx="%g" ry="%g"%s/>'%(x,y,a,b,at(k))
def L(x,y,a,b,**k): return '<line x1="%g" y1="%g" x2="%g" y2="%g"%s/>'%(x,y,a,b,at(k))
AC,NE,LI,GY='#12a594','#d9a13b','#4d9fea','#e4dccb'
A('<defs>')
def G(i,st,v=True): A('<linearGradient id="%s" x1="0" y1="0" x2="%d" y2="%d">'%(i,0 if v else 1,1 if v else 0)+''.join('<stop offset="%s" stop-color="%s"/>'%s for s in st)+'</linearGradient>')
G('sSky',[(0,'#bcd8e8'),(.55,'#dfecf1'),(1,'#f3efe4')]); G('sM1',[(0,'#9fb0b9'),(1,'#c5cdcc')]); G('sM2',[(0,'#7d8786'),(1,'#a49c8d')])
G('sSo',[(0,'#a98f70'),(.35,'#8f7559'),(1,'#5f4c3b')]); G('sDu',[(0,'#b7ada0'),(.6,'#978b7e'),(1,'#7c7064')]); G('sTo',[(0,'#cfc6b9'),(1,'#b9ae9f')])
G('sSt',[(0,'#7f8f93'),(.22,'#dfe7e8'),(.5,'#b3c0c3'),(.8,'#8a999d'),(1,'#647276')],False); G('sSt2',[(0,'#5e7a6c'),(.5,'#6f9180'),(1,'#4d675a')],False)
G('sRi',[(0,'#6db3e6'),(1,'#3d7fb8')]); G('sAc',[(0,'#2cc4b2'),(1,'#0b7f73')]); G('sCl',[(0,'#eac57c'),(1,'#c99335')]); G('sGy',[(0,'#efe9dc'),(1,'#cbbfa6')]); G('sCu',[(0,'#e79a68'),(1,'#a8552a')]); G('sCo',[(0,'#d3d5d1'),(1,'#9da19d')])
A('</defs>')
A(R(-900,-700,3500,1500,fill='url(#sSky)'))
# cordillera
A(P('M-900 420L-600 250L-420 330L-200 120L-40 240L120 60L260 190L380 110L560 260L700 170L860 300L1010 190L1160 290L1330 140L1480 260L1640 150L1800 270L2100 170L2600 380V900H-900z',fill='url(#sM1)'))
A('<g fill="#f7fafb">'+''.join(P(d) for d in ['M-200 120L-262 188L-228 180L-205 212L-176 178L-140 200L-118 180z','M120 60L36 156L74 146L98 186L132 150L170 182L196 134z','M380 110L322 150L352 152L374 178L402 148L440 168L446 156z','M700 170L640 210L676 206L700 232L728 206L768 226L776 214z','M1010 190L950 228L984 226L1010 252L1036 224L1078 244L1084 230z','M1330 140L1240 209L1282 200L1318 240L1352 200L1400 226L1412 203z','M1640 150L1560 206L1602 200L1636 236L1668 200L1712 222L1722 208z','M2100 170L2010 206L2060 208L2100 240L2150 206L2200 216z'])+'</g>')
A(P('M-900 560L-500 380L-160 300L60 210L220 250L330 330L520 470L700 520L900 500L1100 470L1300 420L1450 330L1560 300L1700 330L1900 300L2600 480V1000H-900z',fill='url(#sM2)'))
# embalse Los Bronces
A('<g data-z="elb">'+P('M1470 322Q1500 300 1560 300T1668 322L1650 346Q1560 356 1488 346z',fill='#8b9391')+E(1562,322,84,15,fill='url(#sCl)')+E(1562,318,84,12,fill='#5fa9d8')+P('M1478 326L1500 372H1628L1650 326Q1562 352 1478 326z',fill='#c8c2b4')+P('M1500 372H1628L1638 350Q1562 366 1490 350z',fill='#aaa292')+'</g>')
# nieve sobre el botadero
A('<g class="sn" fill="#fbfdfe">'+P('M-60 268L60 210L150 232L210 262L160 282L96 270L40 300L-20 290z')+P('M222 258Q300 240 384 256L400 268L330 262L290 272L250 264z')+P('M418 322L452 322L470 332L438 330z')+P('M488 397L522 397L540 407L506 404z')+'</g>')
# terreno en corte
A(P('M-900 470L-200 430L40 470L60 604H905L932 642H1650L1760 690L2600 700V1600H-900z',fill='url(#sSo)'))
A('<g fill="none" stroke="#000" opacity=".09" stroke-width="5">'+''.join(P(d) for d in ['M-900 690Q-200 660 300 690T1100 710T2600 760','M-900 770Q0 730 500 760T1500 770T2600 800'])+'</g>')
rk=''.join(E(random.uniform(-300,2000),random.uniform(690,790),random.uniform(5,15),random.uniform(4,9)) for _ in range(75)); A('<g fill="#000" opacity=".1">'+rk+'</g>')
A(P('M60 596H905V610H60z',fill='#c7b092')+P('M932 634H1650L1662 648H932z',fill='#c7b092'))
# botadero
D='M-200 470L-60 392L60 380L150 300L215 256H400L428 324H468L496 400H534L562 478H600L640 604H-200z'
A('<g data-z="bot">'+P(D,fill='url(#sDu)'))
A('<g fill="url(#sTo)">'+P('M205 262L215 252H400L404 264z')+P('M428 320H468L472 332H432z')+P('M496 396H534L538 408H500z')+P('M562 474H600L605 486H566z')+'</g>')
A('<g stroke="#000" stroke-opacity=".12" stroke-width="3" fill="none">'+''.join(P('M%d %dL%d %d'%(x,y,x-28,y+62)) for x,y in [(240,280),(300,290),(360,280),(180,340),(250,370),(330,360),(400,350),(100,410),(180,430),(270,450),(360,440),(440,430),(60,480),(150,500),(240,520),(340,520),(430,505),(510,500),(560,520)])+'</g>')
st=''
for _ in range(90):
    x=random.uniform(40,590); top=256+max(0,(x-400))*1.45+max(0,(210-x))*1.0; y=random.uniform(top+22,594)
    if y<596: s=random.uniform(4,10); st+=P('M%.0f %.0fl%.0f -%.0fl%.0f %.0fl-%.0f %.0fz'%(x,y,s*.7,s*.8,s*.9,s*.5,s*.5,s*.8),fill=random.choice(['#c9beb0','#847767','#a5988a','#5f8f86']),opacity='.75')
A(st)
# riego: tubería y goteros
A(P('M230 248H392M432 316H464M500 392H530',stroke='#2f4a48',stroke_width='5',fill='none',stroke_linecap='round')+'<g class="dr" fill="%s">'%AC+''.join(E(x,y+11,2.6,4.4) for x,y in [(240+i*25,248) for i in range(7)]+[(438,316),(456,316),(506,392),(524,392)])+'</g>')
per=['M250 266Q236 330 262 390T300 500T420 584L600 596','M300 266Q318 340 300 400T360 510T470 588','M350 266Q340 330 372 390T420 500T520 588','M390 270Q402 340 420 400T470 510T560 590','M450 330Q470 400 480 450T540 570','M520 408Q530 460 552 510T600 594']
A('<g class="pc fl" data-f="per">'+''.join(P(d) for d in per)+'</g><g class="ml fl" data-f="melt">'+''.join(P(d) for d in ['M100 300Q150 330 190 390T300 540T430 592','M215 262Q200 330 236 420T330 560','M280 262Q270 350 330 440T440 588','M160 290Q210 370 260 450T380 584'])+'</g></g>')
# canal Los Machos
A('<g data-z="mac">'+P('M196 250L120 300L20 352L-60 372L-150 470L-210 800',fill='none',stroke='#6b5a48',stroke_width='15',stroke_linejoin='round')+P('M196 250L120 300L20 352L-60 372L-150 470L-210 800',fill='none',stroke='#d9ccb8',stroke_width='9',stroke_linejoin='round')+'<g class="ca fl" data-f="mac">'+P('M196 250L120 300L20 352L-60 372L-150 470L-210 800')+'</g></g>')
# piscinas en corte
def pond(x,w,h,i):
    s=16; d='M%g 600L%g %gH%gL%g 600z'%(x,x+s,600+h,x+w-s,x+w)
    A('<clipPath id="cp%s">%s</clipPath>'%(i,P(d))); A(P('M%g 596L%g %gH%gL%g 596z'%(x-7,x+s-4,607+h,x+w-s+4,x+w+7),fill='#26363a')+P(d,fill='#41565a')+'<g clip-path="url(#cp%s)"><rect class="lv" x="%g" y="600" width="%g" height="%g" fill="url(#sAc)"/></g>'%(i,x,w,h))
A('<g data-z="pis">'); pond(648,38,28,'s'); pond(698,78,66,'a'); pond(788,78,66,'b')
A(P('M640 596H905',stroke='#e5dccb',stroke_width='3')+P('M682 610H704M770 650H794',stroke='#1b2a2c',stroke_width='5')+'</g>')
# quebrada y muro
A('<g data-z="cut">'+P('M886 606L906 604L932 644L968 804H866z',fill='#5b4735')+P('M898 640L920 640L944 804H886z',fill='#4a3a2c')+P('M892 676H936L942 704H886z',fill='url(#sAc)',class_='pool')+P('M876 696H948L954 738H872z',fill='url(#sCo)')+P('M876 696H948L950 704H874z',fill='#e6e8e4')+''.join(L(876+i*15,706,874+i*16,736,stroke='#000',stroke_opacity='.13',stroke_width='2') for i in range(1,5))+'<g class="pc fl" data-f="reb">'+P('M896 668Q876 700 886 742T900 806')+P('M936 690Q966 730 940 770T930 806')+'</g></g>')
# río
A(P('M-900 800Q-300 780 200 802T1100 800T2600 806V884Q1500 872 900 884T-900 878z',fill='#cdbb9c')+P('M-900 812Q-300 794 200 814T1100 812T2600 818V868Q1500 856 900 870T-900 864z',fill='url(#sRi)')+'<g class="rv fl" data-f="rio">'+P('M-900 832Q-300 814 200 834T1100 832T2600 838')+P('M-860 850Q-300 834 240 852T1100 850T2600 856')+'</g>'+P('M-900 880Q-300 868 200 886T1100 884T2600 880V1600H-900z',fill='#6d7a4e')+''.join('<g transform="translate(%d %d) scale(%.2f)">%s</g>'%(x,y,s,P('M0 0Q-16 -26 -26 -30M0 0Q-4 -34 0 -46M0 0Q14 -28 26 -34M0 0Q22 -12 34 -14',stroke='#4b5a36',stroke_width='5',fill='none',stroke_linecap='round')) for x,y,s in [(-120,906,1),(60,914,.8),(310,908,1.1),(560,916,.8),(760,908,1),(1010,914,.9),(1190,908,1.1),(1420,914,.8),(1600,908,1),(1800,912,.9)]))
# planta de cátodos
A('<g data-z="sx">'+P('M944 500L956 470H1112L1124 500z',fill='#8fae9f')+R(944,500,180,136,fill='url(#sSt2)')+''.join(L(944+i*9,502,944+i*9,636,stroke='#000',stroke_opacity='.12',stroke_width='2') for i in range(1,20)))
A(R(954,512,160,112,fill='#17302c')+P('M1034 512V624',stroke='#2c4a44',stroke_width='4'))
# sx: dos fases
A(R(964,560,60,54,fill='#0c211e')+R(966,582,56,30,fill='url(#sAc)')+R(966,564,56,18,fill='#e88b3c')+P('M994 530V600',stroke='#cfd8d6',stroke_width='3.5')+'<g class="sp">'+R(980,590,28,5,fill='#e6ecea',rx=2)+R(983,570,22,4,fill='#e6ecea',rx=2)+'</g>'+R(986,522,16,12,fill='#dfe5e3',rx=2))
# ew: placas
A(R(1044,560,62,54,fill='#0c211e')+R(1046,570,58,42,fill='#2f6e9c')+''.join(R(1050+i*8,556 if i%2 else 552,4,52,fill='url(#sCu)' if i%2 else '#aab5b8') for i in range(7))+P('M1048 548H1106M1054 540H1106',stroke='#f2d16b',stroke_width='2.5')+'</g>')
# refino y bombas
A('<g data-z="ref">'+R(1142,566,46,70,fill='url(#sSt)')+E(1165,566,23,7,fill='#dfe7e8')+E(1165,566,17,4.5,fill=AC)+R(1128,622,16,14,fill='#c64b36',rx=3)+E(1136,618,7,7,fill='#e06a52')+P('M1136 612V430H700L560 300H430L408 236H238',fill='none',stroke='#33494b',stroke_width='13',stroke_linejoin='round')+P('M1136 612V430H700L560 300H430L408 236H238',fill='none',stroke='#6f8688',stroke_width='8',stroke_linejoin='round')+''.join(L(x,436,x,602,stroke='#5d6c6e',stroke_width='5') for x in (782,882))+'<g class="pc fl" data-f="ref">'+P('M1136 612V430H700L560 300H430L408 236H238')+'</g></g>')
# conexiones de PLS
A('<g data-z="con">'+P('M598 598H656',fill='none',stroke='#33494b',stroke_width='11')+P('M864 620H912V590H946M1124 600H1144M1188 610H1284',fill='none',stroke='#33494b',stroke_width='11',stroke_linejoin='round')+'<g class="pc fl" data-f="dren">'+P('M598 598H656')+'</g><g class="pc fl" data-f="sx">'+P('M864 620H912V590H946')+P('M1124 600H1144')+'</g><g class="pc fl" data-f="exc">'+P('M1188 610H1284')+'</g></g>')
# cal
A('<g data-z="cal">'+P('M1222 480H1262V570L1249 596H1235L1222 570z',fill='url(#sSt)')+E(1242,480,20,6,fill='#eef2f2')+P('M1224 566L1218 636M1260 566L1266 636',stroke='#5d6c6e',stroke_width='5')+R(1230,596,24,40,fill='#b9c3c4',rx=3)+P('M1254 602H1272V548H1300',fill='none',stroke='#33494b',stroke_width='8',stroke_linejoin='round')+'<g class="li fl" data-f="cal">'+P('M1254 602H1272V548H1300')+'</g></g>')
# reactores en corte
A('<g data-z="rea">')
for i,x in enumerate((1282,1350)):
    A(R(x,558,58,78,fill='url(#sSt)')+E(x+29,558,29,8,fill='#dfe7e8')+R(x+7,570,44,60,fill='#22312f',rx=3)+'<g>'+R(x+9,578,40,50,fill=['url(#sAc)','url(#sCl)'][i])+(R(x+9,600,40,28,fill='url(#sCl)',opacity='.75') if i==0 else '')+'</g>'+R(x+24,526,10,20,fill='#c9d2d3',rx=2)+P('M%d 546V612'%(x+29),stroke='#e6ecea',stroke_width='4')+'<g class="sp">'+R(x+14,608,30,6,fill='#e6ecea',rx=3)+'</g>'+''.join(E(x+14+(j*11)%34,618-(j*13)%36,2.2,2.2,fill='#fff',opacity='.75',class_='bu') for j in range(6)))
A(P('M1340 590H1352M1408 584H1432',stroke='#33494b',stroke_width='10')+'<g class="nc fl" data-f="rc">'+P('M1340 590H1352M1408 584H1432')+'</g></g>')
# clarificador en corte
A('<g data-z="cla">'+P('M1426 572H1610V640L1540 728H1496L1426 640z',fill='#5e6b6e')+'<clipPath id="ccl">'+P('M1434 578H1602V636L1534 718H1502L1434 636z')+'</clipPath><g clip-path="url(#ccl)">'+R(1430,584,176,140,fill='url(#sCl)')+R(1430,584,176,34,fill='#f0d79c')+P('M1430 676Q1518 656 1606 676V730H1430z',fill='url(#sGy)')+'<g class="fa" fill="#fbf7ec">'+''.join(E(random.uniform(1444,1594),random.uniform(596,668),2.6+(k%3)*.7,2.4+(k%3)*.7) for k in range(26))+'</g></g>'+E(1518,574,92,10,fill='none',stroke='#dfe7e8',stroke_width='5')+R(1508,556,20,44,fill='#b9c3c4')+P('M1430 566H1606',stroke='#dfe7e8',stroke_width='4')+P('M1518 600V690M1518 690L1470 660M1518 690L1566 660',stroke='#cfd8d9',stroke_width='4',fill='none')+'</g>')
# salidas
A('<g data-z="sal">'+P('M1606 590H1642V360H1610',fill='none',stroke='#33494b',stroke_width='11',stroke_linejoin='round')+R(1630,606,26,30,fill='#c64b36',rx=4)+E(1643,602,9,9,fill='#e06a52')+P('M1518 726V752H1900',fill='none',stroke='#33494b',stroke_width='11',stroke_linejoin='round')+'<g class="nc fl" data-f="elb">'+P('M1606 590H1642V360H1610')+'</g><g class="gy fl" data-f="str">'+P('M1518 726V752H1900')+'</g></g>')
# desvío
A('<g data-z="des" class="off">'+P('M1379 640V700L1360 806',fill='none',stroke='#3a2d22',stroke_width='20',stroke_linejoin='round')+'<g class="nc fl on" data-f="des">'+P('M1379 640V700L1360 812')+'</g></g>')
# persona, para escala visual
A('<g fill="#d9542b">'+E(1207,612,4.2,4.2,fill='#f2d16b')+P('M1202 618H1212L1211 630H1203z')+P('M1204 630V640M1210 630V640',stroke='#2c3a44',stroke_width='3.4')+'</g>')
open('scene.svg','w').write(''.join(o)); print(len(''.join(o)))

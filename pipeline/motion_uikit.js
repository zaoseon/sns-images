// ═══ UI 조작 룩 프리셋 풀(motion_uikit.js) — 대표 2026-11-28 ═══
// 근거: 대표 11/28 "레퍼런스와 시험본(zaoseon_uilook_a9_v4) 연출을 바탕으로 모션 리스트를 레퍼런스 룩으로 일괄 재조합해 엔진에 모듈화"
//  ① 모든 모션은 무탄성 감속(FX.uiEase = rules_master reel.ui_look 이징 그대로)만 쓴다
//  ② 단독 발동 금지: 프리셋의 움직임은 모두 커서의 클릭·끌기·입력 한 번과 1:1 로 묶인다(시작 시각 = 커서 동작 시각, 자리 = 누른 요소 중심)
//  ③ 대본 장면 '유형'마다 맞는 프리셋을 풀에서 고르고, 편 id 로 씨앗을 달리해 편마다 다르게 고른다(같은 프리셋 연달아 금지)
//  ④ 바탕은 매끈한 단색만(브랜드 reel_rules.UI팔레트). 무늬는 '반전·경고' 1컷 0.2초 이하에서만(window.__zsPatternFlash 로 밝힘)
// 좌표 계산(GEO·계획)과 그리기(그림 함수)를 나눈다: 계획 단계는 따로 만든 잴판으로만 재고, 그리는 판(g)의 상태를 건드리지 않는다.
// 쓰는 법: 페이지에서 motion_fx.js 를 부른 뒤 FXK.UIK.page(대본카드, {seed}) — tools/ui_reel.py 가 페이지를 만든다.
(function(){const FX=typeof window!=='undefined'&&window.FXK;if(!FX||FX.UIK)return;
const cl=FX.cl,mix=FX.mix,E=q=>FX.uiEase(cl(q));
// K-405: 기법 성격별 곡선(모두 넘침 0) — ES 스냅(누름·팝·카드 뒤집힘), EL 부드러운 안착(마스크·셔터·늘이기), EW 전환 와이프(들어갔다 나오는 감속)
const ES=q=>FX.ez.snap(cl(q)),EL=q=>FX.ez.soft(cl(q)),EW=q=>FX.ez.io(cl(q));
const UIK=FX.UIK={};
// ── 표지 사진(대표 2026-12-08 CT ZAOSEON_REEL_COVER_WIRE): 페이지(ui_reel·script_reel)가 coverLoad(dataURL) 로 읽어 두면 표지 구간에만 풀블리드 + 하단 그라데이션.
//  사진이 없으면 아무것도 안 그림 = 지금처럼 다크 단색. 관문 페이지(__zsNoBG)의 간격·균형 검사는 배경 층처럼 사진을 빼고 글만 재고,
//  자오선 판 검사(html_motion 자오선_판_검사)는 __zsShowCover 를 켜고 사진째 잰다(표지 구간 = window.ZS_COVER.끝 까지만 예외).
UIK.coverLoad=src=>{if(!src)return null;return window.__zsCover=new Promise(r=>{const i=new Image();i.onload=i.onerror=()=>r(i);window.__zsCoverImg=i;i.src=src})};
UIK.coverPhoto=(g,tint)=>{const im=window.__zsCoverImg;if(!im||!im.naturalWidth||(window.__zsNoBG&&!window.__zsShowCover))return false;
 const s=Math.max(1080/im.naturalWidth,1920/im.naturalHeight),w=im.naturalWidth*s,h=im.naturalHeight*s,c=String(tint||'#0D0D10').slice(0,7);
 g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.drawImage(im,(1080-w)/2,(1920-h)/2,w,h);
 const gr=g.createLinearGradient(0,420,0,1920);gr.addColorStop(0,c+'00');gr.addColorStop(.2,c+'A6');gr.addColorStop(.55,c+'E0');gr.addColorStop(1,c+'F5');g.fillStyle=gr;g.fillRect(0,420,1080,1500);g.restore();return true};   /* 하단 그라데이션: 글 칸(390~1425) 아래쪽부터 짙게 — 흰 글자가 사진 위에서 읽히게 */
// ── 팔레트: 브랜드 reel_rules.UI팔레트(없으면 기본 딥 다크 + 에메랄드) ──
UIK.pal=()=>{const R=(FX.BRAND&&FX.BRAND.reel_rules)||{},U=R.UI팔레트||{};
 const P_=Object.assign({배경:['#0D0D10','#1D1D1F'],글:'#FFFFFF',강조:'#10B981',강조누름:'#0E9F6E',강조위글:'#0D0D10',흰칩:'#FFFFFF',흰칩글:'#0D0D10',탭바탕:'#134E3A',탭글:'#FFFFFF'},U,((window.ZS_PALETTE||{}).역할색)||{});
 return Object.assign(P_,{강조글:P_.강조글||P_.강조})};   // 대표 2026-11-28 '포스터 세트 안에서 편마다 돌리기': tools/ui_reel.py 가 고른 팔레트의 역할색(window.ZS_PALETTE)이 브랜드 기본보다 이김
UIK.fam=()=>{const R=(FX.BRAND&&FX.BRAND.reel_rules)||{};return (R.글꼴만||[])[0]||(FX.BRAND.fonts||{}).title||'PL'};
const font=(w,s)=>`${w} ${Math.round(s)}px ${UIK.fam()}`;
// ── 씨앗 난수(편 id → 같은 편은 늘 같은 선택, 다른 편은 다른 선택) ──
UIK.rng=seed=>{let h=1779033703^String(seed).length;for(const c of String(seed)){h=Math.imul(h^c.charCodeAt(0),3432918353);h=h<<13|h>>>19}
 return ()=>{h=Math.imul(h^h>>>16,2246822507);h=Math.imul(h^h>>>13,3266489909);return ((h^=h>>>16)>>>0)/4294967296}};

// ═══════ ① 좌표 계산 모듈 ═══════
const MZ=(()=>{let c=null;return ()=>c||(c=document.createElement('canvas').getContext('2d'))})();
const ink=(t,f)=>{const m=MZ();m.font=f;const r=m.measureText(t);return {w:r.width,a:r.actualBoundingBoxAscent,d:r.actualBoundingBoxDescent}};
const wrap=(t,f,maxw)=>{const ws=String(t).split(' ').filter(Boolean),out=[];let cur='';ws.forEach(w=>{const n=cur?cur+' '+w:w;if(ink(n,f).w<=maxw)cur=n;else{if(cur)out.push(cur);cur=w}});if(cur)out.push(cur);return out};
const fitS=(t,w,max,maxw,min=60)=>{let s=max;while(s>min&&ink(t,font(w,s)).w>maxw)s-=2;return s};
UIK.GEO=()=>{const S=FX.SPEC,x0=S.safe[0],x1=S.safe[2],top=S.top[3],bot=S.bottom[1],L=(window.ZS_UI||{}).켄번즈||{};
 const Z=(L.확대||[1,1.025])[1];
 return {x0,x1,top,bot,CX:(x0+x1)/2,CY:(top+bot)/2,Z,PADX:30,W:(x1-x0)-60,GMIN:60*1+Math.ceil(((bot-top)/2)*(Z-1))+6}};
// 세로 쌓기: 덩어리 사이·위·아래 간격을 모두 같게(균형 리듬). 최대 확대에서도 위·아래 60px 를 지키는 간격(GMIN) 이상이어야 한다
UIK.stack=(hs,G)=>{const H=hs.reduce((a,b)=>a+b,0),g=((G.bot-G.top)-H)/(hs.length+1);if(g<G.GMIN)return null;let y=G.top+g;return {g,ys:hs.map(h=>{const r=y;y+=h+g;return r})}};
// 글 덩어리(여러 줄): 잉크 기준 높이. 줄 사이 = 글자 × 0.42 (관문 0.35~0.5)
const textBlock=(lines,f,s)=>{const m=lines.map(l=>ink(l,f)),gap=Math.round(s*.42),base=[];let y=0;m.forEach((x,k)=>{const a=Math.max(x.a,s*.5);if(k)y+=gap;base.push(y+a);y+=a+Math.max(x.d,0)});
 return {lines,f,s,A:base[0],base,gap,h:y,w:Math.max(...m.map(x=>x.w))}};   // 줄마다 잉크(괄호·쉼표 포함)를 재서 줄 사이 잉크 간격을 글자 × 0.42 로 똑같이(관문 0.35~0.5배)
// 풀이(어절마다 따로 그리는 글): 관문은 위아래 줄의 '겹치는 낱말 쌍'마다 간격을 잰다(0.35배 이상, 절반 넘게 겹치면 0.5배 이하).
// 그래서 줄 높이를 한 값으로 두지 않고, 낱말 쌍마다 잉크를 재서 그 범위 가운데로 다음 줄 자리를 정한다.
const wordBlock=(lines,f,s,maxw=1e9)=>{const sw=ink(' ',f).w,L=lines.map(l=>{const tw=ink(l,f).w;let x=-tw/2;return l.split(' ').map(w=>{const m=ink(w,f),o={w,x,x1:x+m.w,a:m.a,d:m.d};x+=m.w+sw;return o})});
 const lo=.355*s,hi=.495*s,base=[];let ok=true;
 const span=(U,ws)=>{let need=-1e9,cap=1e9;ws.forEach(o=>U.forEach(p=>{const ov=Math.min(o.x1,p.x1)-Math.max(o.x,p.x);if(ov<=0)return;need=Math.max(need,lo+o.a+p.d);if(ov>=.5*Math.min(o.x1-o.x,p.x1-p.x))cap=Math.min(cap,hi+o.a+p.d)}));
  if(need<-1e8)need=.42*s+Math.max(...ws.map(o=>o.a))+Math.max(...U.map(p=>p.d));return [need,cap]};
 L.forEach((ws,k)=>{if(!k){base.push(Math.max(...ws.map(o=>o.a)));return}const U=L[k-1],x0=ws[0].x,x1=ws[ws.length-1].x1;let best=null;
  for(const dx of [0,40,-40,80,-80,120,-120]){if(x0+dx<-maxw/2||x1+dx>maxw/2)continue;const sh=ws.map(o=>({...o,x:o.x+dx,x1:o.x1+dx})),[n,c]=span(U,sh);if(!best||(c>=n&&best.c<best.n)){best={dx,n,c,sh}}if(c>=n)break}
  L[k]=best.sh;if(best.c<best.n)ok=false;base.push(base[k-1]+(best.c>=best.n?(best.n+best.c)/2:best.n))});
 return {ok,lines,f,s,A:base[0],base,words:L,h:base[base.length-1]+Math.max(...L[L.length-1].map(o=>Math.max(0,o.d))),w:Math.max(...lines.map(l=>ink(l,f).w))}};
// 숫자 낱말(화면글 안 숫자) — 넘버 롤링용
const digits=t=>/\d/.test(String(t||''));

// ── 프리셋 풀: 유형 → 쓸 수 있는 프리셋(모두 커서 동작 1개 이상과 묶임) ──
UIK.POOL={
 '공개(하나를 보여 줌)':['탭','칩','숫자','마커'],
 '관계·짝(둘 이상을 잇기)':['관계','칩','탭'],
 '숫자·비율':['숫자','입력','마커'],
 '날짜·시각':['숫자','입력','탭'],
 '비교':['탭','관계','마커'],
 '용어·키워드':['마커','입력','칩'],
 '정리·마무리':['입력','마커'],
 '기본':['마커','입력','탭']};
UIK.PRESETS={탭:'탭 전환(커서가 탭을 누르면 선택 표시가 미끄러짐)',칩:'태그 칩 래핑(커서가 칩을 차례로 눌러 켬)',숫자:'넘버 롤링(커서가 재생 단추를 누르면 숫자가 굴러 맞춰짐)',
 관계:'관계 잇기(커서가 띠·항목을 차례로 누르면 선이 이어짐)',마커:'마커 드래그(커서가 낱말을 끌면 형광 마커가 칠해짐)',입력:'커서 타이핑(커서가 입력칸을 누르면 글이 쳐짐)',
 단추:'버튼 모핑(커서가 단추를 누르면 로더 → 완료) + 스냅 펀치(끝 장면 큰 말)'};
// 장면 → 프리셋 고르기: 쓸 수 없는 것(숫자 없는 장면의 숫자 등) 빼고, 앞 장면과 같은 것 빼고, 씨앗으로 고름
UIK.choose=(D,seed)=>{const r=UIK.rng(seed),out=[];let prev=null;
 (D['장면']||[]).forEach((s,i)=>{let pool=(UIK.POOL[s['유형']]||UIK.POOL['기본']).slice();if(s['프리셋'])pool=[s['프리셋']];
  pool=pool.filter(p=>p!=='숫자'||(s['화면글']||[]).some(digits));
  if(pool.length>1)pool=pool.filter(p=>p!==prev);const fresh=pool.filter(p=>!out.includes(p));if(fresh.length)pool=fresh;const k=pool[Math.floor(r()*pool.length)]||'마커';out.push(k);prev=k});return out};

// 장면 하나의 계획: 덩어리(제목 묶음 · 위젯 · 풀이) 자리, 누를 요소 자리, 커서 동작 시각
UIK.planScene=(D,i,kind,G,titles)=>{const s=D['장면'][i],[t0,t1]=s['초'],T=s['화면글']||[''],FW=G.W;
 for(const k of [1,.94,.88,.82,.76]){
  // 제목: 글 폭에 맞춰 120→72px, 그래도 넘치면 두 줄(두 줄 제목은 마커·입력 프리셋을 쓰지 않음) · 생년 등 나머지 화면글은 줄마다
  const TS=fitS(T[0],800,Math.max(96,120*k),FW,72),SS=Math.max(60,72*k),BS=60,hl=wrap(T[0],font(800,TS),FW);
  if(hl.length>1&&(kind==='마커'||kind==='입력'))throw new Error('제목이 두 줄이라 '+kind+' 프리셋을 못 씀');
  const head=textBlock(hl,font(800,TS),TS),subL=T.slice(1).flatMap(x=>wrap(x,font(700,SS),FW)),sub=subL.length?textBlock(subL,font(700,SS),SS):null;
  const mgT=Math.min(64,Math.max(14,Math.round(TS*.4))),same=Math.abs(TS-SS)<=.3*TS;   // 크기가 ±30% 안이면 관문은 제목·생년을 한 요소로 봄 → 줄 사이 글자 × 0.5 이하
  const inGap=sub?Math.max(mgT+2,Math.round(Math.min(SS*.62,same?TS*.46:1e9))):0;   // 화면글 묶음 안 간격: 제목 둘레(글자×0.4)보다 넓고 생년 × 0.7 이하
  let headH=head.h+(sub?inGap+sub.h:0);
  const mg=Math.min(64,Math.max(14,Math.round(TS*.4)))+4;   // 마커 칠 = 글 둘레(관문 '붙음' 둘레)만큼 넉넉히
  const ul=Math.max(mg,52)+4;   // 입력칸 밑줄: 글과 그림 사이 48px 이상
  if(kind==='마커')headH+=mg*2;if(kind==='입력')headH+=ul+6;
  // 줄 사이가 관문 범위(0.35~0.5배)에 못 들어가는 줄 바꿈이면 폭을 줄여 다시 나눔(괄호·쉼표 낱말이 위아래로 겹치는 경우)
  const btx=s['풀이']?(Array.isArray(s['풀이'])?s['풀이'].join(' '):s['풀이']):'';let body=null;
  if(btx){for(const mw of [FW,FW-60,FW-120,FW-180,FW-240]){const b_=wordBlock(wrap(btx,font(700,BS),mw),font(700,BS),BS,FW);if(!body||b_.ok&&!body.ok)body=b_;if(b_.ok)break}}
  // 위젯
  let wid=null;
  if(kind==='탭'){const st=Math.max(0,Math.min(i-1,titles.length-4)),it=titles.slice(st,st+4),cols=it.length<=2?it.length:2,rows=Math.ceil(it.length/cols),cw=(FW-(cols-1)*48)/cols,ch=120;   // 이 장면 탭이 늘 보이게 4칸 창을 옮김
   wid={h:rows*ch+(rows-1)*48,cells:it.map((x,j)=>({t:x,c:j%cols,r:Math.floor(j/cols),w:cw,h:ch})),on:Math.max(0,i-st)}}
  else if(kind==='칩'){const it=UIK.related(D,i,titles).slice(0,3),f=font(800,64),ch=120,rows=[[]];let x=0;
   it.forEach(t=>{const w=ink(t,f).w+112;if(rows[rows.length-1].length&&x+w>FW){rows.push([]);x=0}rows[rows.length-1].push({t,w});x+=w+48});
   wid={h:rows.length*ch+(rows.length-1)*48,rows,ch}}
  else if(kind==='관계'){const it=UIK.related(D,i,titles).slice(0,3),f=font(800,64),ws=it.map(t=>ink(t,f).w+112),ch=120;
   wid=it.length>=3?{h:ch*2+60,nodes:it,ws,ch,tri:1}:{h:ch,nodes:it.length>1?it:[it[0],titles.find(x=>x!==it[0])||'나'],ws,ch,tri:0}}
  else if(kind==='숫자'){wid={h:124,btn:124}}
  const blocks=[headH].concat(wid?[wid.h]:[],body?[body.h]:[]),st=UIK.stack(blocks,G);
  if(!st)continue;
  const P={i,kind,t0,t1,G,head,sub,inGap,mg,ul,body,wid,k,g:st.g};let bi=0;P.yHead=st.ys[bi++];if(wid)P.yWid=st.ys[bi++];if(body)P.yBody=st.ys[bi++];
  UIK.targets(P,titles,T);return P}
 throw new Error('장면 '+(s.id||i)+': 글이 많아 위·아래 여백 60px 안에 안 들어가요 — 풀이를 줄이세요')};
// 이 장면과 이어지는 항목(풀이에 나오는 다른 장면 제목 · 없으면 이웃 장면 제목)
UIK.related=(D,i,titles)=>{const s=D['장면'][i],me=titles[i],txt=String(Array.isArray(s['풀이'])?s['풀이'].join(' '):s['풀이']||''),base=x=>String(x).replace(/띠$/,'');
 const hit=titles.filter(x=>x!==me&&txt.includes(base(x)));const out=[me].concat(hit);
 if(out.length<2)titles.filter(x=>x!==me).slice(0,2).forEach(x=>out.push(x));return out};
// 누를 요소 자리와 커서 동작(시각 · 자리 · 동작 이름) — 시각은 모두 장면 시작 기준
UIK.targets=(P,titles,T)=>{const G=P.G,x0=G.x0+G.PADX,c=P.t0,A=[];
 const headCY=P.yHead+(P.kind==='마커'?P.mg:0)+P.head.A*.55;
 if(P.kind==='탭'){const w=P.wid,cols=Math.max(...w.cells.map(q=>q.c))+1,tw=cols*w.cells[0].w+(cols-1)*48,ox=G.CX-tw/2;
  w.cells.forEach(q=>{q.x=ox+q.c*(q.w+48);q.y=P.yWid+q.r*(q.h+48)});const on=w.cells[w.on];A.push({t:c+.35,act:'tab',x:on.x+on.w/2,y:on.y+on.h/2,rect:[on.x,on.y,on.w,on.h]})}
 else if(P.kind==='칩'){const w=P.wid;let tt=c+.35;w.rows.forEach((row,ri)=>{const tw=row.reduce((a,q)=>a+q.w,0)+(row.length-1)*48;let x=G.CX-tw/2;
   row.forEach(q=>{q.x=x;q.y=P.yWid+ri*(w.ch+48);q.h=w.ch;A.push({t:tt,act:'click',x:x+q.w/2,y:q.y+q.h/2,rect:[x,q.y,q.w,q.h]});q.t_on=tt;tt+=.4;x+=q.w+48})})}
 else if(P.kind==='관계'){const w=P.wid,y=P.yWid,ch=w.ch;w.pos=w.tri?[[G.CX,y+ch/2],[G.CX-G.W/2+w.ws[1]/2,y+ch*1.5+60],[G.CX+G.W/2-w.ws[2]/2,y+ch*1.5+60]]
   :[[G.CX-G.W/2+w.ws[0]/2,y+ch/2],[G.CX+G.W/2-w.ws[1]/2,y+ch/2]];
  w.on=[];w.pos.forEach((p,j)=>{const tt=c+.35+j*.42;w.on.push(tt);A.push({t:tt,act:'click',x:p[0],y:p[1],rect:[p[0]-w.ws[j]/2,p[1]-ch/2,w.ws[j],ch]})})}
 else if(P.kind==='숫자'){const b=P.wid.btn,cx=G.CX,cy=P.yWid+b/2;P.btn={cx,cy,r:b/2};A.push({t:c+.35,act:'click',x:cx,y:cy,rect:[cx-b/2,cy-b/2,b,b]})}
 else if(P.kind==='마커'){const w=P.head.w,xa=G.CX-w/2,xb=G.CX+w/2;P.mk={xa,xb,y:headCY};A.push({t:c+.35,act:'slider',x:xa,y:headCY,rect:[xa-P.mg,P.yHead,w+P.mg*2,P.head.h+P.mg*2],drag:[xb,c+.8]})}
 else if(P.kind==='입력'){const w=Math.min(G.W,P.head.w+2*P.mg+40),cy=P.yHead+P.head.h+P.ul;P.fld={x:G.CX-w/2,w,y:cy};A.push({t:c+.35,act:'click',x:G.CX,y:P.yHead+P.head.h/2,rect:[G.CX-w/2,P.yHead,w,P.head.h+24]})}
 P.acts=A;P.trig=A[0].t;   // 이 장면 움직임의 방아쇠 = 첫 커서 동작
 P.wordT=P.trig+.25;       // 풀이 어절은 방아쇠 뒤에
 return P};
// 끝 장면(CTA): 큰 말 · 이유 · 단추. 단추를 누르면 로더 → 완료, 이어서 큰 말 스냅 펀치(같은 클릭의 연쇄)
UIK.planCTA=(D,T0,T1,G)=>{const C=D['CTA']||{},FW=G.W;
 for(const k of [1,.92,.85]){let QS=Math.max(88,104*k);while(QS>84&&wrap(C['큰말']||'',font(800,QS),FW).length>2)QS-=4;const RS=Math.max(60,64*k),BS=Math.max(64,64*k);
  const q=textBlock(wrap(C['큰말']||'',font(800,QS),FW),font(800,QS),QS),r=C['이유']?textBlock(wrap(C['이유'],font(700,RS),FW),font(700,RS),RS):null;
  const lb=textBlock(wrap(C['단추']||'',font(800,BS),FW-2*60),font(800,BS),BS),bh=Math.max(140,Math.round(lb.h+2*Math.max(52,BS*.4+28)));
  const st=UIK.stack([q.h].concat(r?[r.h]:[],[bh]),G);if(!st)continue;let bi=0;
  const P={kind:'단추',t0:T0,t1:T1,q,r,yQ:st.ys[bi++],yR:r?st.ys[bi++]:0,yB:st.ys[bi++],bh,BS,lb,label:C['단추']||'',G};
  P.btn={x:G.CX-FW/2,y:P.yB,w:FW,h:bh,cx:G.CX,cy:P.yB+bh/2};P.acts=[{t:T0+1.2,act:'click',x:P.btn.cx,y:P.btn.cy,rect:[P.btn.x,P.btn.y,FW,bh]}];P.trig=T0+1.2;return P}
 throw new Error('CTA 글이 많아 안 들어가요')};
UIK.planCover=(D,T1,G)=>{const C=D['표지']||{},FW=G.W;
 for(const k of [1,.9,.8]){const HS=Math.max(96,132*k),SS=Math.max(60,66*k);
  const h=textBlock(wrap(C['훅']||'',font(800,HS),FW),font(800,HS),HS),s=C['보조']?textBlock(wrap(C['보조'],font(700,SS),FW),font(700,SS),SS):null;
  const st=UIK.stack([h.h].concat(s?[s.h]:[]),G);if(!st)continue;return {kind:'표지',t0:0,t1:T1,h,s,yH:st.ys[0],yS:s?st.ys[1]:0,acts:[]}}
 throw new Error('표지 글이 많아요')};
// 커서 길: 장면마다 방아쇠 0.3초 전부터 다음 요소로 감속 이동 → 누름. 끌기(마커)는 누른 채 끝점까지
UIK.cursorPath=(plans,G)=>{const P=[],park=[G.x1-40,G.bot-150];let cur=park;
 plans.forEach(p=>{(p.acts||[]).forEach(a=>{P.push({t:Math.max(0,a.t-.32),x:cur[0],y:cur[1]});P.push({t:a.t,x:a.x,y:a.y,act:a.act,mv:.28});cur=[a.x,a.y];
  if(a.drag){P.push({t:a.drag[1],x:a.drag[0],y:a.y,mv:a.drag[1]-a.t});cur=[a.drag[0],a.y]}})});
 if(P.length)P.unshift({t:Math.max(0,P[0].t-.6),x:park[0],y:park[1]});return P};

// ═══════ ② 그리기 모듈 — 색·글꼴·투명도는 그릴 때마다 직접 정하고 save/restore 로 닫는다 ═══════
const T_=(g,t,x,y,{f,col,al='center',alpha=1})=>{g.save();g.globalAlpha=alpha;g.font=f;g.textAlign=al;g.textBaseline='alphabetic';g.fillStyle=col;g.fillText(t,x,y);g.restore()};
const RR=(g,x,y,w,h,r,col,alpha=1)=>{g.save();g.globalAlpha=alpha;g.fillStyle=col;g.beginPath();g.roundRect(x,y,w,h,Math.min(r,w/2,h/2));g.fill();g.restore()};
const press=(g,cx,cy,on,fn)=>{g.save();if(on){g.translate(cx,cy);g.scale(.97,.97);g.translate(-cx,-cy)}fn();g.restore()};
const drawText=(g,B,y,col,{alpha=1,x=null,al='center'}={})=>{const G=UIK.GEO();B.lines.forEach((l,k)=>T_(g,l,x==null?G.CX:x,y+B.base[k],{f:B.f,col,al,alpha}))};
// 어절 시차(0.15초) — 방아쇠 뒤에만
const drawWords=(g,B,y,t,t0,col)=>{const G=UIK.GEO();let k=0;B.words.forEach((ws,li)=>ws.forEach(o=>{const q=E((t-t0-k*.15)/.3);T_(g,o.w,G.CX+o.x,y+B.base[li],{f:B.f,col,al:'left',alpha:mix(.28,1,q)});if(q>0)FX.mark('어절시차');k++}))};   // 옅게 깔린 문장(28%) → 어절마다 0.15초 진해짐
const rollStr=(s,q)=>String(s).replace(/\d+/g,m=>String(Math.round(+m*q)).padStart(m.length,'0'));
UIK.drawScene=(g,P,t,pal,bg)=>{const G=P.G,u=t-P.t0,tr=P.trig;
 // 제목 묶음(화면글): 장면 시작에 컷으로 놓임. 숫자 프리셋은 방아쇠 뒤 굴러 맞춰짐, 입력은 방아쇠 뒤 쳐짐, 마커는 끌린 만큼 칠해짐
 const yH=P.yHead+(P.kind==='마커'?P.mg:0);let tTxt=P.head.lines[0];
 if(P.kind==='입력'){const n=[...tTxt].length,c=t<tr?0:Math.min(n,Math.floor((t-tr-.08)/.07)+1);tTxt=[...tTxt].slice(0,Math.max(0,c)).join('');
  g.save();g.strokeStyle=pal.강조;g.lineWidth=6;g.beginPath();g.moveTo(P.fld.x,P.fld.y);g.lineTo(P.fld.x+P.fld.w,P.fld.y);g.stroke();g.restore();
  const nAll=[...P.head.lines[0]].length,typed=t>=tr?[...tTxt].length:0;if(typed<nAll&&(Math.floor(t*2.5)%2===0||t<tr+.08)){const cw=tTxt?ink(tTxt,P.head.f).w:0;g.save();g.fillStyle=pal.강조;g.fillRect(G.CX-ink(P.head.lines[0],P.head.f).w/2+cw+P.mg+2,P.yHead,8,P.head.h);g.restore()}
  if(t>=tr)FX.mark('커서타이핑')}
 if(P.kind==='마커'){const a=P.acts[0],q=t<tr?0:E((t-tr)/(a.drag[1]-tr)),xa=P.mk.xa-P.mg,xe=P.mk.xb+P.mg,xb=mix(xa,xe,q);
  RR(g,xa,P.yHead,xe-xa,P.head.h+P.mg*2,16,pal.탭바탕);if(xb-xa>4)RR(g,xa,P.yHead,xb-xa,P.head.h+P.mg*2,16,pal.강조);if(t>=tr)FX.mark('마커드래그');
  g.save();g.beginPath();g.rect(xb,0,1080,1920);g.clip();drawText(g,P.head,yH,pal.탭글);g.restore();   // 칠하기 전 자리(탭바탕) 위 글
  g.save();g.beginPath();g.rect(0,0,xb,1920);g.clip();drawText(g,P.head,yH,pal.강조위글);g.restore()}
 else if(P.kind==='입력'){drawText(g,P.head,yH,pal.글,{alpha:.28});if(tTxt)drawText(g,{...P.head,lines:[tTxt]},yH,pal.글,{x:G.CX-ink(P.head.lines[0],P.head.f).w/2,al:'left'})}
 else drawText(g,P.head,yH,pal.글);
 if(P.sub){const yS=yH+P.head.h+P.inGap;let ls=P.sub.lines;if(P.kind==='숫자'){const q=t<tr?0:E((t-tr-.05)/.6);ls=ls.map(l=>rollStr(l,q));if(t>=tr)FX.mark('넘버롤링')}
  drawText(g,{...P.sub,lines:ls},yS,pal.강조글)}
 // 위젯
 const w=P.wid;
 if(P.kind==='탭'){const on=w.cells[w.on],a=P.acts[0],pr=t>=a.t&&t<a.t+.1,sl=E((t-a.t-.1)/.25),prev=w.cells[(w.on+w.cells.length-1)%w.cells.length];
  w.cells.forEach(q=>{if(!(pr&&q===on))RR(g,q.x,q.y,q.w,q.h,q.h/2,pal.탭바탕)});
  if(pr)press(g,on.x+on.w/2,on.y+on.h/2,true,()=>RR(g,on.x,on.y,on.w,on.h,on.h/2,pal.강조누름));
  if(t>=a.t+.1){const x=mix(prev.x,on.x,sl),y=mix(prev.y,on.y,sl);RR(g,x,y,on.w,on.h,on.h/2,pal.강조);if(sl<1)FX.mark('컴포넌트모핑')}
  w.cells.forEach(q=>{const lit=q===on&&t>=a.t+.2;press(g,q.x+q.w/2,q.y+q.h/2,pr&&q===on,()=>{const f=font(800,64),m=ink(q.t,f);T_(g,q.t,q.x+q.w/2,q.y+q.h/2+m.a/2-2,{f,col:lit?pal.강조위글:pal.탭글})})});FX.mark('탭전환')}
 else if(P.kind==='칩'){w.rows.flat().forEach(q=>{const on=t>=q.t_on,pr=on&&t<q.t_on+.1,f=font(800,64),m=ink(q.t,f);
   press(g,q.x+q.w/2,q.y+q.h/2,pr,()=>{RR(g,q.x,q.y,q.w,q.h,q.h/2,on?(pr?pal.강조누름:pal.강조):pal.흰칩);T_(g,q.t,q.x+q.w/2,q.y+q.h/2+m.a/2-2,{f,col:on?pal.강조위글:pal.흰칩글})})});FX.mark('태그칩래핑')}
 else if(P.kind==='관계'){const f=font(800,64),n=w.pos.length;
  for(let j=1;j<n+(w.tri?1:0);j++){const A=w.pos[j-1],B=w.pos[j%n],ts=w.on[Math.min(j,n-1)]+(j===n?.42:0),q=E((t-ts)/.35);if(q<=0)continue;
   const dx=B[0]-A[0],dy=B[1]-A[1],L=Math.hypot(dx,dy),ux=dx/L,uy=dy/L,ra=(Math.abs(ux)*w.ws[(j-1)%n]/2+Math.abs(uy)*w.ch/2)+30,rb=(Math.abs(ux)*w.ws[j%n]/2+Math.abs(uy)*w.ch/2)+30;
   const ax=A[0]+ux*ra,ay=A[1]+uy*ra,bx=B[0]-ux*rb,by=B[1]-uy*rb;g.save();g.strokeStyle=pal.강조;g.lineWidth=8;g.lineCap='round';g.beginPath();g.moveTo(ax,ay);g.lineTo(mix(ax,bx,q),mix(ay,by,q));g.stroke();g.restore();FX.mark('관계잇기')}
  w.pos.forEach((p,j)=>{const on=t>=w.on[j],pr=on&&t<w.on[j]+.1,ww=w.ws[j],m=ink(w.nodes[j],f);press(g,p[0],p[1],pr,()=>{RR(g,p[0]-ww/2,p[1]-w.ch/2,ww,w.ch,w.ch/2,on?(pr?pal.강조누름:pal.강조):pal.흰칩);T_(g,w.nodes[j],p[0],p[1]+m.a/2-2,{f,col:on?pal.강조위글:pal.흰칩글})})})}
 else if(P.kind==='숫자'){const b=P.btn,a=P.acts[0],pr=t>=a.t&&t<a.t+.1,done=t>=a.t+.7;press(g,b.cx,b.cy,pr,()=>{g.save();g.fillStyle=pr?pal.강조누름:pal.강조;g.beginPath();g.arc(b.cx,b.cy,b.r,0,7);g.fill();g.fillStyle=pal.강조위글;g.strokeStyle=pal.강조위글;g.lineWidth=12;g.lineCap='round';g.lineJoin='round';
   if(!done){g.beginPath();g.moveTo(b.cx-b.r*.22,b.cy-b.r*.36);g.lineTo(b.cx+b.r*.38,b.cy);g.lineTo(b.cx-b.r*.22,b.cy+b.r*.36);g.closePath();g.fill()}else{g.beginPath();g.moveTo(b.cx-b.r*.35,b.cy+2);g.lineTo(b.cx-b.r*.08,b.cy+b.r*.3);g.lineTo(b.cx+b.r*.4,b.cy-b.r*.3);g.stroke()}g.restore()})}
 // 풀이
 if(P.body)drawWords(g,P.body,P.yBody,t,P.wordT,pal.글)};
UIK.drawCTA=(g,P,t,pal)=>{const G=P.G,u=t-P.t0,dc=t-P.trig,b=P.btn;
 const pq=dc>=.6&&dc<.6+.32?mix((((window.ZS_UI||{}).펀치||{}).확대||1.06),1,E((dc-.6)/.32)):1;   // 스냅 펀치: 단추 완료 직후 큰 말 한 번(같은 클릭의 연쇄)
 g.save();if(pq!==1){const cy=P.yQ+P.q.h/2;g.translate(G.CX,cy);g.scale(pq,pq);g.translate(-G.CX,-cy);FX.mark('스냅펀치')}drawText(g,P.q,P.yQ,pal.글);g.restore();
 if(P.r)drawText(g,P.r,P.yR,pal.글);
 const pr=dc>=0&&dc<.1,q1=E((dc-.1)/.2),q2=E((dc-.45)/.25),bw=dc<.1?b.w:(dc<.45?mix(b.w,b.h,q1):mix(b.h,b.w,q2));
 press(g,b.cx,b.cy,pr,()=>RR(g,b.cx-bw/2,b.y,bw,b.h,b.h/2,pr?pal.강조누름:pal.강조));
 const yL=b.y+(b.h-P.lb.h)/2;
 if(dc<.1)press(g,b.cx,b.cy,pr,()=>drawText(g,P.lb,yL,pal.강조위글));
 else if(dc<.45){g.save();g.strokeStyle=pal.강조위글;g.lineWidth=10;g.lineCap='round';const a0=dc*10;g.beginPath();g.arc(b.cx,b.cy,b.h*.26,a0,a0+4.2);g.stroke();g.restore();FX.mark('컴포넌트모핑')}
 else{const c=E((dc-.5)/.25);drawText(g,P.lb,yL,pal.강조위글,{alpha:c})}};
UIK.drawCover=(g,P,t,pal)=>{drawText(g,P.h,P.yH,pal.글);if(P.s)drawText(g,P.s,P.yS,pal.강조글)};
// 무늬 1컷(반전·경고만, 0.2초 이하) — 단색 원칙의 예외라 시각을 밝힌다
UIK.flash=(g,t,t0,pal)=>{const u=t-t0;if(u<0||u>=.18)return false;g.save();g.fillStyle=pal.강조;g.fillRect(0,0,1080,1920);g.translate(540,960);g.rotate(-.5);g.fillStyle=pal.배경[0];for(let x=-1700;x<1700;x+=140)g.fillRect(x,-1700,70,3400);g.restore();FX.mark('무늬반전');return true};

// ═══════ ③ 페이지 조립: 대본 카드 → 시간표 · 계획 · 커서 · 소리 · 그리기 ═══════
UIK.page=(D,{seed=D.id||'x',canvas='cv'}={})=>{const g=document.getElementById(canvas).getContext('2d'),G=UIK.GEO(),pal=UIK.pal();
 const SC=D['장면'],T_COV=SC[0]['초'][0],T_CTA=SC[SC.length-1]['초'][1],DUR=T_CTA+3.0;
 const titles=SC.map(s=>String((s['화면글']||[''])[0]).split(' ')[0]);   // 탭·칩·관계 이름표 = 화면글 첫 낱말(예: '쥐띠 84·96…' → '쥐띠')
 const kinds=UIK.choose(D,seed);
 const planFit=i=>{const s=SC[i],alt=[kinds[i]].concat(UIK.POOL[s['유형']]||UIK.POOL['기본'],['마커','입력']).filter((k,j,a)=>a.indexOf(k)===j&&(k!=='숫자'||(s['화면글']||[]).some(digits)));let err=null;
  for(const k of alt){try{const P=UIK.planScene(D,i,k,G,titles);if(k!==kinds[i])kinds[i]=k;return P}catch(e){err=e}}throw err};   // 글이 많은 장면은 위젯이 작은 프리셋으로(위·아래 60px 를 지킴)
 const plans=[UIK.planCover(D,T_COV,G)].concat(SC.map((s,i)=>planFit(i)),[UIK.planCTA(D,T_CTA,DUR,G)]);
 const CUR=UIK.cursorPath(plans,G);
 const flashes=SC.map((s,i)=>/반전|경고/.test(String(s['역할']||'')+String(s['유형']||''))?s['초'][0]:null).filter(x=>x!=null);
 // 프리셋 ↔ 커서 대조표(관문 UI프리셋_검사가 읽는다): 움직임 시작 = 커서 동작 시각, 자리 = 누른 요소
 window.__zsUIK=plans.filter(p=>p.acts&&p.acts.length).flatMap(p=>p.acts.map(a=>({프리셋:p.kind,t:+a.t.toFixed(3),act:a.act,rect:a.rect.map(v=>+v.toFixed(1)),xy:[+a.x.toFixed(1),+a.y.toFixed(1)]})));
 window.__zsCUR=CUR;window.__zsPatternFlash=flashes.map(t=>[t,.18]);window.UIK_PLAN=SC.map((s,i)=>[s.id,s['유형'],kinds[i]]);
 // 소리: 커서 동작과 같은 프레임(uiCues) + 장면 컷 소프트 우쉬 + 숫자 굴림 스크롤 + 입력 타건 + 끝 단추 모핑·확인음
 const S=[...FX.uiCues(CUR,{fps:60}).map(c=>({...c,v:.4}))];
 SC.forEach(s=>S.push({t:s['초'][0],k:'소프트우쉬',v:.5,lead:0}));S.push({t:T_CTA,k:'소프트우쉬',v:.5,lead:0});
 plans.forEach(p=>{if(p.kind==='숫자')S.push({t:p.trig+.05,k:'스크롤',v:.5,lead:0});if(p.kind==='입력'){const n=[...p.head.lines[0]].length;for(let j=1;j<n;j++)S.push({t:p.trig+.08+j*.07,k:'타건',v:.3,lead:0})}
  if(p.kind==='단추'){S.push({t:p.trig+.1,k:'소프트우쉬',ui:'morph',v:.5,lead:0},{t:p.trig+.5,k:'확인음',v:.4,lead:0})}});
 window.SFX=S.map(c=>({...c,t:Math.round(c.t*60)/60})).sort((a,b)=>a.t-b.t);window.DROP=[];window.CUTS=[];
 window.DUR=DUR;window.coverT=Math.min(.5,T_COV/2);window.CTAT=[T_CTA,(D['CTA']||{})['큰말']||''];window.COVT=[(D['표지']||{})['훅'],(D['표지']||{})['보조']].filter(Boolean);window.COVE=T_COV;
 window.FX=['어절시차','마우스커서','컴포넌트모핑','켄번즈','스냅펀치'].concat([...new Set(kinds)].map(k=>({탭:'탭전환',칩:'태그칩래핑',숫자:'넘버롤링',관계:'관계잇기',마커:'마커드래그',입력:'커서타이핑'})[k]));
 window.CORE_FX_SKIP=Object.assign({'박자 격자(--음악)':'UI 룩 프리셋 렌더 — 박자 파일 없이 장면 시각은 대본 카드 초 그대로'},window.CORE_FX_SKIP||{});
 const sceneAt=t=>plans.findIndex(p=>t>=p.t0&&t<p.t1);
 function draw(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;const k=Math.max(0,sceneAt(t)),P=plans[k],bg=pal.배경[k%pal.배경.length];
  g.fillStyle=bg;g.fillRect(0,0,1080,1920);
  const fl=flashes.find(x=>t>=x&&t<x+.18);
  if(fl!=null&&UIK.flash(g,t,fl,pal)){}else{
   // 미세 줌: 장면마다 1 → 확대값(감속), 글 칸 가운데 기준. 계획이 최대 확대까지 셈해 간격(GMIN)을 잡아 둠
   const s=P.kind==='표지'?1:mix(1,G.Z,E((t-P.t0)/Math.max(.01,P.t1-P.t0)));g.save();if(s>1.0001){g.translate(G.CX,G.CY);g.scale(s,s);g.translate(-G.CX,-G.CY);FX.mark('켄번즈')}
   if(P.kind==='표지')UIK.drawCover(g,P,t,pal);else if(P.kind==='단추')UIK.drawCTA(g,P,t,pal);else UIK.drawScene(g,P,t,pal,bg);g.restore()}
  // 커서는 줌 밖 화면 좌표 — 줌을 반영해 실제로 누르는 자리와 맞춘다
  const zs=t=>{const j=sceneAt(t),Q=plans[Math.max(0,j)];return Q.kind==='표지'?1:mix(1,G.Z,E((t-Q.t0)/Math.max(.01,Q.t1-Q.t0)))};
  const path=CUR.map(p=>{const z=zs(p.t);return {...p,x:G.CX+(p.x-G.CX)*z,y:G.CY+(p.y-G.CY)*z}});
  FX.layerBG(g,()=>FX.cursor(g,t,{path,color:pal.글,edge:pal.배경[0]}));if(CUR.length&&t>=CUR[0].t)FX.mark('마우스커서');
  FX.frame(g,Object.assign({ai:D['정월']===true?FX.BRAND.ai:''},pal.액자||{}))}   // 고정 요소도 편 팔레트로(알약 = 타이포색, 글 = 바탕색)
 window.seek=t=>draw(Math.min(t,DUR-.001));draw(0);return {plans,kinds,CUR}};
// ═══════ ④ 조판 데이터 위 모션만(대표 2026-11-28 "조판은 무조건 기존 엔진 그대로, motion_fx.js는 모션만 얹을 것") ═══════
// 좌표·줄바꿈·글자 크기·카드 자리는 tools/reel_layout.py 가 기존 조판 엔진(editor/instatoon_render.py layout_text)으로 계산해 window.ZS_LAYOUT 에 넣는다.
// 여기서는 그 값을 읽기만 한다 — 새로 재거나 줄을 바꾸지 않는다. 입히는 것: 어절별 순차 등장(페이드업) · 커서 클릭(조판 데이터의 target 좌표) · 무탄성 감속(FX.uiEase).
// 바탕 = 브랜드 UI팔레트 배경 첫 색 단색, 앱 카드 = UI팔레트.카드. 무늬 없음.
UIK.layoutPage=(L,D,{canvas='cv'}={})=>{const g=document.getElementById(canvas).getContext('2d'),R=(FX.BRAND&&FX.BRAND.reel_rules)||{},U=R.UI팔레트||{},UL=window.ZS_UI||{};
 // 색: 브랜드 UI팔레트(딥다크 + 앱 카드) — 시안·승인 팔레트가 있으면 그 역할색(tools/ui_reel.py branding_palette, 노션 원문 역할)이 이김
 const PR=((window.ZS_PALETTE||{}).역할색)||{};
 const pal=Object.assign({배경:(U.배경||['#0D0D10'])[0],글:U.글||'#FFFFFF',부:U.강조||'#10B981',강조:U.강조||'#10B981',강조위글:U.강조위글||'#0D0D10',카드:U.카드||'#EEEEEA',카드글:U.카드글||'#0D0D10'},PR,{배경:(PR.배경||[(U.배경||['#0D0D10'])[0]])[0]});
 const TH=(PR.판&&PR.판.length?PR.판:[Object.assign({},pal)]).map(x=>Object.assign({},pal,x,{배경:(x.배경||[pal.배경])[0]||pal.배경}));   // 판: 기본(원문 역할) · 반전(채도 색 전면, 대표 11/28 노션 참고 이미지)
 const setTh=k=>Object.assign(pal,TH[k%TH.length]);
 const fam=UIK.fam(),FW={'Paperlogy-8ExtraBold.ttf':800,'Paperlogy-7Bold.ttf':700,'Paperlogy-9Black.ttf':900},fnt=b=>`${FW[b.font]||800} ${b.size}px ${fam}`;
 const STEP=UL.어절_기본_s||.2,SMIN=(UL.어절_시차_s||[.15,.25])[0],RISE=UL.어절_상승_px||28,WLEN=UL.어절_길이_s||.45,Z=L.zoom||1,ZC=[L.cx,(L.zone[0]+L.zone[1])/2];
 // 좌표는 조판 데이터 그대로(제목 = 칸 왼쪽 + (칸 폭 − 줄 폭)/2 · 카드 글 = 카드 왼쪽 + 여백). 여기서 재지 않는다.
 const cxL=(l,x0,w)=>l.ix?x0+w/2-(l.ix[0]+l.ix[1])/2:x0+(w-l.w)/2;   /* 가운데 정렬 = 줄 잉크 가로 범위의 가운데(조판 데이터 ix) */
 const lines=(b,Y,x0,w,ck)=>b.lines.map(l=>({t:l.t,x:cxL(l,x0,w),y:Y+(l.base-b.ink0),f:fnt(b),ck}));   // 색은 역할 이름(ck)으로 — 그릴 때 그 장면 판에서 읽음
 const LN=o=>{g.save();g.font=o.f;g.fillStyle=pal[o.ck]||o.col;g.textAlign='left';g.textBaseline='alphabetic';g.fillText(o.t,o.x,o.y);g.restore()};
 const words=(b,Y,x0,w,al)=>b.lines.flatMap((l,li)=>{const lx=al==='center'?cxL(l,x0,w):x0;return l.words.map(o=>({t:o.t,x:lx+o.dx,w:o.w,y:Y+(l.base-b.ink0),li,top:Y+(l.ink[0]-b.ink0),bot:Y+(l.ink[1]-b.ink0),f:fnt(b)}))});
 const CW=[L.safe[0]+30,L.safe[1]-30],cw=CW[1]-CW[0];
 const titleWords=T=>T?T.items.flatMap(it=>words(it,T.y+it.y_ink,CW[0],cw,'center').map(o=>({...o,ck:T.onCard?'카드글':(it.role==='부'?'부':'글'),role:it.role}))):[];
 const cardWords=c=>c?words(c.body,c.y0+c.pad[1],c.x0+c.pad[0],c.x1-c.x0-2*c.pad[0],'center').map(o=>({...o,ck:'카드글'})):[];   /* 카드 안 글 가운데 정렬 */
 const stag=(ws,t0,step)=>ws.forEach((o,k)=>o.t0=t0+k*step);
 // 기법 고르기: 151개 목록 중 레퍼런스 룩(무탄성 감속·커서와 1:1·조판 좌표 유지)에 맞는 것만, 편 id 씨앗으로 장면마다 다르게(이웃 장면과 겹치지 않게)
 let sd=0;String(D.id||'x').split('').forEach(c=>sd=(sd*31+c.charCodeAt(0))>>>0);const rnd=()=>(sd=(sd*1664525+1013904223)>>>0)/4294967296;
 const pick=(pool,prev)=>{const c=pool.filter(x=>x!==prev);return c[Math.floor(rnd()*c.length)]};
 const REV=['어절시차','마스크상승','타자기','카드뒤집기','핵심어강조자막','글자셔터','글자스태거','마스크올라오기'],   /* 대표 2026-12-05 'UI 룩 엔진 기법 종류를 늘려서': 등장 기법 3개 추가(무탄성 감속·조판 좌표 그대로) */
 TRN=['아이리스','대각선와이프','점매치컷','풀백리빌'],DIG=['슬롯롤링','문자스크램블'];
 // 목록 문서 규칙 '편마다 2~3 묶음 · 앞 3편과 3개 넘게 겹치면 막음': 편 단위로 묶음을 좁혀 고르고, 앞 3편이 쓴 기법(ZS_FX_AVOID, tools/ui_reel.py 가 기법 대장에서 넣음)은 뒤로 미룸
 const AV=new Set(window.ZS_FX_AVOID||[]),shuf=a=>a.map(x=>[rnd(),x]).sort((p,q)=>p[0]-q[0]).map(x=>x[1]),pickN=(pool,n)=>[...shuf(pool.filter(x=>!AV.has(x))),...shuf(pool.filter(x=>AV.has(x)))].slice(0,n);
 const GRIDALT=AV.has('카드뒤집기')&&!AV.has('물결링');   /* 대표 12/05: 앞 3편이 카드뒤집기를 썼으면 격자 칩은 뒤집지 않고 누른 자리에서 동심원이 퍼짐 */
 /* K-405(2026-12-09 MOTION_AND_BRAND_FIX): 편당 2개를 i%2 로 번갈이하던 묶음(epREV slice(0,2))·진입 '연속변형' 고정을 푼다.
    장면마다 대본 '유형' → FX.USE 상황 풀(엔진 190개 목록의 상황별 표)에서 이 렌더러가 실제로 그리는 이름만 골라, 편 id 씨앗으로 이웃 장면과 겹치지 않게 · 편 안 새 이름 먼저 · 앞 3편 기법(AV)은 뒤로. */
 const REVALL=REV.concat(['타이포팝','글자늘이기']),TRNALL=['연속변형','아이리스','대각선와이프','점매치컷','풀백리빌','원와이프'];
 const USEMAP={'공개(하나를 보여 줌)':'훅(첫 1초)','관계·짝(둘 이상을 잇기)':'관계·궁합','숫자·비율':'숫자·통계','날짜·시각':'숫자·통계','비교':'개념 설명','용어·키워드':'개념 설명','정리·마무리':'끝장면(행동)','기본':'개념 설명'};
 const USE=FX.USE||{},sitOf=i=>USE[USEMAP[(D['장면'][i]||{})['유형']]||'개념 설명']||[];
 const choose=(pool,pref,prev,usedEp)=>{const ok=pool.filter(x=>x!==prev);const rank=x=>(usedEp.has(x)?4:0)+(AV.has(x)?2:0)+(pref.includes(x)?0:1);const best=Math.min(...ok.map(rank));const c=shuf(ok.filter(x=>rank(x)===best));return c[0]||pool[0]};
 const epUsedR=new Set(),epUsedT=new Set();let prevR=null,prevT=null;
 const epDIG=pickN(DIG,1)[0],epPAIR=pickN(['곡선화살표','궤적선'],1)[0],epTRI=pickN(['삼각형그리기','별자리선긋기'],1)[0];
 const SC=L.scenes,DUR=L.cta.t[1],acts=[],used=new Set(['훅직격','마우스커서','켄번즈','버튼상태전환','컴포넌트모핑','스냅펀치']);   // K-405: 카메라줌은 플라이인 전환(연속변형·풀백리빌) 장면이 있을 때만 적음(그리지 않은 기법을 적지 않음, K-235)
 /* 박자(대표 11/28 '배정된 BGM의 비트에 맞춰'): tools/ui_reel.py 가 고른 곡의 BPM·첫 박(beat_grid) */
 const BGM=window.ZS_BGM||L.bgm||{bpm:120,offset:0},BT=60/(BGM.bpm||120),BO=BGM.offset||0,nb=t=>BO+Math.ceil((t-BO)/BT-1e-6)*BT;
 const TRW=.35,FLY=.28,FLYZ=1.35,PH=.1,PS1=.07,PS2=.08,PS=PS1+PS2,PMID=1.25;   /* 대형 펀치 0.25초(꽂힘 0.1 → 빠르게 0.07 → 안착 0.08) */   /* 전환 카메라 플라이인(0.28초, 대표 승인 '전환 때만 1.03 넘게') · 첫 박자 대형 펀치 머무름 0.18 + 안착 0.22 */
 let pr_=null,pt_=null,pd_=null,lastClick=[L.cx,ZC[1]];
 SC.forEach((s,i)=>{const t0=s.t[0],t1=s.t[1];s.TW=titleWords(s.title);
   /* 첫 박자 대형 펀치(대표 11/28): 전환이 끝나는 첫 박에 제목 첫 묶음이 크게 꽂혔다가 조판 엔진의 제목 자리로 안착 */
   s.pb=Math.min(nb(t0+FLY-.06),t0+FLY+.2);s.pe=s.pb+PH+PS;const it0=s.title&&s.title.items[0];
   const w0=s.TW[0];if(it0&&s.card&&w0){const top=w0.top,h=w0.bot-w0.top,band0=L.zone[0]+60,band1=s.card.y0-48;   /* 크게 꽂히는 건 핵심 낱말(제목 첫 어절)만 */
    s.punch={cx:w0.x+w0.w/2,cy:top+h/2,top,h,S:Math.max(1,Math.min(800/w0.w,(band1-band0)/h,3.2)),by:(band0+band1)/2,bx:CW[0]+cw/2};used.add('훅직격')}
   s.TW.forEach((o,k)=>{o.len=.15;o.p0=!!(s.punch&&k===0);o.t0=t0});s.TW.filter(o=>!o.p0).forEach((o,k)=>o.t0=t0+k*.03);   /* 제목·칩은 장면 시작부터(위아래 균형), 첫 박자에 제목 첫 묶음이 크게 튀어나왔다 제자리로 */   // 제목은 0.3초 안에 다 섬(균형 리듬 0.4초), 어절이 2개를 넘으면 한 번에
  s.tc=s.target?Math.min(Math.max(s.pe+.12,t0+.35),t0+.6*(t1-t0)):null;s.CWs=cardWords(s.card);
  const tok=String((D['장면'][i]['화면글']||[''])[0]).split(/\s/)[0],key=tok.replace(/띠$/,'');
  s.kw=tok?(s.CWs.find(o=>o.t.includes(tok))||s.CWs.find(o=>key&&o.t.includes(key))):null;   // 핵심어 = 화면글 첫 낱말이 든 어절(없으면 '띠'를 뺀 낱말)
  { const pool=REVALL.filter(k=>(k!=='핵심어강조자막'||s.kw)&&(k!=='카드뒤집기'||s.tc!=null));   // 핵심어 없는 장면 = 핵심어강조자막 빼고 · 누를 카드 없는 장면 = 카드뒤집기 빼고
    s.rev=choose(pool,sitOf(i),prevR,epUsedR);epUsedR.add(s.rev);prevR=s.rev;used.add(s.rev) }
  s.from=lastClick.slice();s.fromRect=i?(SC[i-1].target?SC[i-1].target.rect:null):[CW[0],L.cover.hook.y,cw,L.cover.hook.h];
  { const pool=TRNALL.filter(k=>(k!=='연속변형'||(s.card&&s.fromRect))&&(k!=='풀백리빌'||s.card));   // 연속 변형은 앞 장면에서 누른 상자가 있고 이 장면에 카드가 있을 때만(앞 장면 요소 → 이 장면 카드로 늘어남)
    s.trn=choose(pool,USE['전환']||[],prevT,epUsedT);epUsedT.add(s.trn);prevT=s.trn;used.add(s.trn==='연속변형'?'컴포넌트모핑':s.trn);if(s.trn==='연속변형'||s.trn==='풀백리빌')used.add('카메라줌') }
  s.dig=s.TW.some(o=>o.role==='부'&&/\d/.test(o.t))?epDIG:null;if(s.dig)used.add(s.dig);
  s.D=s.diagram||null;if(s.D){s.D.chips.forEach((c,k)=>c.t0=t0+k*.03);if(s.D.chips.length)used.add('칩줄세우기');used.add({격자:'스포트라이트',스포트:'스포트라이트',짝:epPAIR,삼각:epTRI,잇기:'노드불켜기'}[s.D.kind]);if(s.D.kind==='격자')used.add(GRIDALT?'물결링':'카드뒤집기');if(s.D.kind!=='격자'&&s.D.kind!=='스포트')used.add('노드불켜기')}   // 그림 칸: 칩줄세우기 → 커서가 칩을 누르면 그림 기법
  if(s.CWs.length){const st=s.tc+(s.D?.15:.1),avail=t1-.45-st;
   if(s.rev==='타자기'){const n=s.CWs.reduce((a,o)=>a+[...o.t].length+1,0),cs=Math.min(.06,Math.max(.025,avail/Math.max(1,n)));let k=0;s.CWs.forEach(o=>{o.t0=st+k*cs;o.cs=cs;k+=[...o.t].length+1})}
   else if(s.rev==='마스크상승'){const nl=Math.max(...s.CWs.map(o=>o.li))+1,ls=Math.min(STEP,Math.max(.08,(t1-.45-st)/Math.max(1,nl-1)));s.CWs.forEach(o=>o.t0=st+o.li*ls)}
   else if(s.rev==='카드뒤집기'){s.CWs.forEach(o=>o.t0=s.tc+.3)}
   else{const fin=t1-.45-st;if((s.CWs.length-1)*SMIN<=fin)stag(s.CWs,st,Math.max(SMIN,Math.min(STEP,fin/Math.max(1,s.CWs.length-1))));else{const nl=Math.max(...s.CWs.map(o=>o.li))+1;s.CWs.forEach(o=>o.t0=st+o.li*Math.min(SMIN,fin/Math.max(1,nl-1)))}}}   // 마지막 어절이 장면 끝 0.45초 전에 서도록 — 어절이 많으면 줄마다 함께
  if(s.target){acts.push({t:s.tc,x:s.target.x,y:s.target.y,act:'click',rect:s.target.rect,kind:s.D?'칩':'카드'});lastClick=[s.target.x,s.target.y];if(!s.D)used.add('카드누름')}
  // 형광반전: 풀이가 다 뜬 뒤 커서가 핵심어를 왼쪽→오른쪽으로 끌어 칠함(시간이 남는 장면만)
  const lastT=s.CWs.length?Math.max(...s.CWs.map(o=>o.t0+(o.cs?[...o.t].length*o.cs:WLEN))):t0;s.lastT=lastT;
  if(s.kw&&s.rev!=='핵심어강조자막'&&t1-lastT>=.75&&AV.has('형광반전')&&!AV.has('핵심어뽑기')){s.pk={t:lastT+.15,d:.35,o:s.kw};used.add('핵심어뽑기');acts.push({t:s.pk.t,x:s.kw.x+s.kw.w/2,y:(s.kw.top+s.kw.bot)/2,act:'click',rect:[s.kw.x,s.kw.top,s.kw.w,s.kw.bot-s.kw.top],kind:'핵심어뽑기'})}   /* 대표 12/05: 앞 3편이 형광반전을 썼으면 커서가 핵심어를 눌러 나머지 어절이 가라앉음 */
  else if(s.kw&&s.rev!=='핵심어강조자막'&&t1-lastT>=.75){s.hl={t:lastT+.15,d:.4,o:s.kw};used.add('형광반전');
   acts.push({t:s.hl.t,x:s.kw.x+6,y:(s.kw.top+s.kw.bot)/2,act:'slider',rect:[s.kw.x,s.kw.top,s.kw.w,s.kw.bot-s.kw.top],kind:'형광반전',drag:[s.kw.x+s.kw.w-6,s.hl.t+s.hl.d]})}
   /* 박자마다 작은 사건(대표 11/28 '0.5초 정지 금지'): 풀이가 다 선 뒤 장면 끝까지 — 칩 차례로 불켜기 · 형광 띠가 다음 어절로 · 생년 숫자 다시 굴림 */
   s.beats=[];let bt=nb(Math.max(lastT,s.hl?s.hl.t+s.hl.d:0,s.pk?s.pk.t+s.pk.d:0,s.tc||0)+.05);while(bt<t1-.12){s.beats.push(bt);bt+=BT}if(s.beats.length){used.add('박자사건');if(s.D&&s.D.chips.length>1)used.add('노드불켜기')}});
 const C=L.cta;C.QW=lines(C.q,C.q.y,CW[0],cw,C.q.onCard?'카드글':'글');C.CWs=cardWords(C.card);stag(C.CWs,C.t[0]+.1,SMIN);used.add('어절시차');
 C.fromRect=SC.length&&SC[SC.length-1].target?SC[SC.length-1].target.rect:null;stag(C.CWs,C.t[0]+FLY+.05,SMIN);C.tc=Math.min(C.t[0]+FLY+.2+SMIN*C.CWs.length,C.t[1]-1.6);acts.push({t:C.tc,x:C.target.x,y:C.target.y,act:'click',rect:C.target.rect,kind:'단추'});
 acts.sort((a,b)=>a.t-b.t);
 const park=[L.safe[1]-40,L.zone[1]-150],CUR=[];let cur=park;acts.forEach(a=>{CUR.push({t:Math.max(0,a.t-.32),x:cur[0],y:cur[1]});CUR.push({t:a.t,x:a.x,y:a.y,act:a.act,mv:.28});cur=[a.x,a.y];if(a.drag){CUR.push({t:a.drag[1],x:a.drag[0],y:a.y,mv:a.drag[1]-a.t});cur=[a.drag[0],a.y]}});
 if(CUR.length)CUR.unshift({t:Math.max(0,CUR[0].t-.6),x:park[0],y:park[1]});
 window.__zsUIK=acts.map(a=>({프리셋:a.kind,t:+a.t.toFixed(3),act:a.act,rect:a.rect.map(v=>+(+v).toFixed(1)),xy:[+a.x.toFixed(1),+a.y.toFixed(1)]}));window.__zsCUR=CUR;window.__zsPatternFlash=[];window.__zsTransit=SC.flatMap(s=>[[s.t[0],(s.trn==='연속변형'||s.trn==='풀백리빌')?FLY:TRW]].concat(s.punch?[[s.pb,PH+PS]]:[])).concat([[C.t[0],FLY]]).map(x=>[+x[0].toFixed(3),+x[1].toFixed(3)]);   /* 장면 진입 움직임 구간(플라이인·대형 펀치) — 관문 간격·균형 검사는 이 순간만 뺌 */
 window.UIK_PLAN=SC.map(s=>[s.id,s.trn+((s.trn==='연속변형'||s.trn==='풀백리빌')?'+카메라플라이인':'')+(s.punch?'+대형펀치':''),s.rev+(s.dig?'+'+s.dig:'')+(s.hl?'+형광반전':'')+(s.beats.length?'+박자사건'+s.beats.length:'')]);window.__zsLayout=L;
 const S=[...FX.uiCues(CUR,{fps:60}).map(c=>({...c,v:.4}))];SC.forEach(s=>{S.push({t:s.t[0],k:'소프트우쉬',v:.5,lead:0});if(s.rev==='타자기')s.CWs.forEach((o,k)=>{if(k%2===0)S.push({t:o.t0,k:'타건',v:.15,lead:0})});if(s.dig)S.push({t:s.t[0]+.05,k:'스크롤',v:.4,lead:0})});
 S.push({t:C.t[0],k:'소프트우쉬',v:.5,lead:0},{t:C.tc+.1,k:'소프트우쉬',ui:'morph',v:.5,lead:0},{t:C.tc+.5,k:'확인음',v:.4,lead:0});
 window.SFX=S.map(c=>({...c,t:Math.round(c.t*60)/60})).sort((a,b)=>a.t-b.t);window.DROP=[];window.CUTS=[];
 window.DUR=DUR;window.coverT=Math.min(.5,L.cover.t[1]/2);window.CTAT=[C.t[0],(D['CTA']||{})['큰말']||''];window.COVT=[(D['표지']||{})['훅'],(D['표지']||{})['보조']].filter(Boolean);window.COVE=L.cover.t[1];
 window.FX=[...used];
 window.CORE_FX_SKIP=Object.assign({'박자 격자(--음악)':'배정 BGM 박자(ZS_BGM, beat_grid)로 장면 안 사건을 맞춤 — 장면 경계는 대본 카드 초'},window.CORE_FX_SKIP||{});
 // ── 그리기(모션만) ──
 const TX=(o,txt,x,y,a=1,col)=>{if(a<=0)return;if(o.hlDraw&&col===undefined){o.hlDraw();return}g.save();g.globalAlpha=a;g.font=o.f;g.textAlign='left';g.textBaseline='alphabetic';g.fillStyle=col||pal[o.ck]||o.col;g.fillText(txt,x,y);g.restore()};
 const fade=(o,t)=>{const q=E((t-o.t0)/(o.len||WLEN));if(q<=0)return;if(o.hlDraw){o.hlDraw();return}TX(o,o.t,o.x,o.y+(1-q)*RISE,q);FX.mark('어절시차')};
 const scr=(txt,q,pool)=>[...txt].map((c,k)=>/\d/.test(c)&&q<1&&k/txt.length>q-.15?pool[Math.floor((q*37+k*7)*10)%pool.length]:c).join('');
 const press=(cx,cy,k,fn)=>{g.save();if(k<1){g.translate(cx,cy);g.scale(k,k);g.translate(-cx,-cy)}fn();g.restore()};
 const card=c=>{if(c.wrap&&!c._now)return;g.save();g.fillStyle=pal.카드;g.beginPath();g.roundRect(c.x0,c.y0,c.x1-c.x0,c.y1-c.y0,c.r);g.fill();g.restore()};
 const hx=h=>[1,3,5].map(i=>parseInt(String(h).slice(i,i+2),16)),lc=(a,b,q)=>{const A=hx(a),B=hx(b);return '#'+A.map((v,i)=>Math.round(mix(v,B[i],q)).toString(16).padStart(2,'0')).join('')};
 /* 연속 변형(대표 11/28 '탭을 클릭하면 그 칩이 다음 장면의 카드로 매끄럽게 늘어나며'): 앞 장면에서 누른 요소의 상자 → 이 장면 카드 상자, 색도 강조 → 카드 */
 const morphCard=(c,from,q)=>{if(c.wrap)return;if(!from){card(c);return}const x=mix(from[0],c.x0,q),y=mix(from[1],c.y0,q),w=mix(from[2],c.x1-c.x0,q),h=mix(from[3],c.y1-c.y0,q),r=mix(Math.min(from[3]/2,40),c.r,q);g.save();g.fillStyle=pal.카드;/* 색 섞임(탁한 중간색) 없이 모양만 늘어남 */g.beginPath();g.roundRect(x,y,w,h,Math.min(r,w/2,h/2));g.fill();g.restore();if(q<1)FX.mark('컴포넌트모핑')};
 const beatK=(s,t)=>{if(!s.beats||!s.beats.length||t<s.beats[0])return null;let k=0;while(k+1<s.beats.length&&t>=s.beats[k+1])k++;return {k,u:t-s.beats[k]}};
 const zoomAt=(s,t)=>s?mix(1,Z,E((t-s.t[0])/Math.max(.01,s.t[1]-s.t[0]))):1;
 const cardBody=(s,t)=>{const c=s.card;
  if(s.hl){const o=s.hl.o;o.hlDraw=t>=s.hl.t?()=>{const q=E((t-s.hl.t)/s.hl.d);g.save();g.fillStyle=pal.강조;g.fillRect(o.x,o.top,o.w*q,o.bot-o.top);   // 형광반전: 띠는 글자 잉크 상자 안, 낱말은 제자리 순서에서 한 번만(칠한 데까지 색 반전)
   const gr=g.createLinearGradient(o.x,0,o.x+o.w,0),st=Math.max(0,Math.min(1,q));gr.addColorStop(0,pal.강조위글);gr.addColorStop(st,pal.강조위글);gr.addColorStop(Math.min(1,st+.0001),pal[o.ck]);gr.addColorStop(1,pal[o.ck]);
   g.font=o.f;g.textAlign='left';g.textBaseline='alphabetic';g.fillStyle=gr;g.fillText(o.t,o.x,o.y);g.restore();FX.mark('형광반전')}:null}
  if(s.rev==='타자기'){let last=null;s.CWs.forEach(o=>{const n=[...o.t].length,k=Math.max(0,Math.min(n,Math.floor((t-o.t0)/o.cs)+1));if(t<o.t0)return;const sub=[...o.t].slice(0,k).join('');TX(o,sub,o.x,o.y);last={o,x:o.x+(k<n?o.w*k/n:o.w)}});
   if(last&&t<Math.max(...s.CWs.map(o=>o.t0+[...o.t].length*o.cs))+.2){g.save();g.fillStyle=pal.강조;g.fillRect(last.x+4,last.o.top,6,last.o.bot-last.o.top);g.restore()}if(last)FX.mark('타자기')}
  else if(s.rev==='마스크상승'){s.CWs.forEach(o=>{const q=EL((t-o.t0)/WLEN);if(q<=0)return;g.save();g.beginPath();g.rect(c.x0,o.top-6,c.x1-c.x0,o.bot-o.top+12);g.clip();TX(o,o.t,o.x,o.y+(1-q)*(o.bot-o.top+12));g.restore();FX.mark('마스크상승')})}
  else if(s.rev==='핵심어강조자막'){s.CWs.forEach(o=>{const q=E((t-o.t0)/WLEN);if(q<=0)return;if(o===s.kw){g.save();g.globalAlpha=q;g.fillStyle=pal.강조;g.fillRect(o.x,o.top+(o.bot-o.top)*.55,o.w*q,(o.bot-o.top)*.45);g.restore();FX.mark('핵심어강조자막')}fade(o,t)})}
  else if(s.rev==='카드뒤집기'){if(t>=s.tc+.3)s.CWs.forEach(o=>TX(o,o.t,o.x,o.y))}
  else if(s.rev==='글자셔터'){s.CWs.forEach(o=>{const q=EL((t-o.t0)/WLEN);if(q<=0)return;const h=o.bot-o.top+12,m=(o.top+o.bot)/2;g.save();g.beginPath();g.rect(o.x-4,m-h*q/2,o.w+8,h*q);g.clip();TX(o,o.t,o.x,o.y);g.restore();FX.mark('글자셔터')})}   /* 어절이 가운데에서 위아래로 열림(감속, 넘침 없음) */
  else if(s.rev==='글자스태거'){s.CWs.forEach(o=>{if(t<o.t0)return;const ch=[...o.t];g.save();g.font=o.f;let x=o.x;ch.forEach((c_,k)=>{const q=E((t-o.t0-k*.03)/.3);const w_=g.measureText(c_).width;if(q>0)TX(o,c_,x,o.y+(1-q)*RISE*.6,q);x+=w_});g.restore();FX.mark('글자스태거')})}   /* 글자가 한 자씩 0.03초 차로 떠오름(기울기 없음 — 레퍼런스 룩) */
  else if(s.rev==='마스크올라오기'){s.CWs.forEach(o=>{const q=EL((t-o.t0)/WLEN);if(q<=0)return;g.save();g.beginPath();g.rect(o.x-4,o.top-6,o.w+8,o.bot-o.top+12);g.clip();TX(o,o.t,o.x,o.y+(1-q)*(o.bot-o.top+12));g.restore();FX.mark('마스크올라오기')})}   /* 어절마다 보이지 않는 선 아래에서 올라옴(마스크상승은 줄 단위) */
  else if(s.rev==='타이포팝'){s.CWs.forEach(o=>{const q=ES((t-o.t0)/.28);if(q<=0)return;const cx=o.x+o.w/2,cy=(o.top+o.bot)/2,k=mix(.7,1,q);g.save();g.translate(cx,cy);g.scale(k,k);g.translate(-cx,-cy);TX(o,o.t,o.x,o.y,Math.min(1,q*1.6));g.restore();if(q<1)FX.mark('타이포팝')})}   /* K-405: 어절이 0.7배에서 제 크기로 스냅(넘침 0 — UI 룩, 원문 1.08 팝은 legacy 만) */
  else if(s.rev==='글자늘이기'){s.CWs.forEach(o=>{if(t<o.t0)return;const q=EL((t-o.t0)/.4),ch=[...o.t];if(q>=1){TX(o,o.t,o.x,o.y);return}g.save();g.font=o.f;const ws=ch.map(c_=>g.measureText(c_).width),tot=ws.reduce((a,b)=>a+b,0),sp=(1-q)*Math.min(22,o.w*.25/Math.max(1,ch.length-1));let x=o.x+o.w/2-(tot+sp*(ch.length-1))/2;ch.forEach((c_,k)=>{TX(o,c_,x,o.y,Math.min(1,q*1.4));x+=ws[k]+sp});g.restore();if(q<1)FX.mark('글자늘이기')})}   /* K-405: 자간이 벌어진 채 들어와 조판 자리(자간 0)로 모임 — 끝 프레임 = 조판 좌표 그대로 */
  else s.CWs.forEach(o=>fade(o,t));
  if(s.pk&&t>=s.pk.t){const q=E((t-s.pk.t)/s.pk.d);FX.mark('핵심어뽑기');s.CWs.forEach(o=>{if(o===s.pk.o||t<o.t0)return;const a=1-.62*q;g.save();g.fillStyle=pal.카드;g.globalAlpha=1-a;g.fillRect(o.x-2,o.top-2,o.w+4,o.bot-o.top+4);g.restore()})}   /* 핵심어 빼고 나머지 어절이 카드색으로 가라앉음 */
};
 const chipD=(c,on,a=1,sx=1,k=1)=>{if(a<=0)return;const D_=null;g.save();g.globalAlpha=a*(!on&&pal.강조===pal.카드?.6:1);/* 켜짐·꺼짐 색이 같은 판(네온 판 등)은 꺼진 칩을 가라앉혀 구분 */g.translate(c.x,c.y);g.scale(Math.max(.03,sx)*k,k);g.fillStyle=on?pal.강조:pal.카드;g.beginPath();g.roundRect(-c.w/2,-c.R,c.w,2*c.R,c.rad);g.fill();
  if(sx>.85){g.fillStyle=on?pal.강조위글:pal.카드글;g.font=c.f;if(c.ink){g.textAlign='left';g.textBaseline='alphabetic';g.fillText(c.t,-(c.ink[0]+c.ink[2])/2,-(c.ink[1]+c.ink[3])/2)}else{g.textAlign='center';g.textBaseline='middle';g.fillText(c.t,0,4)}}g.restore()};   /* 칩 글 = 잉크 상자 가운데 */
 const edgePt=(A,B,o)=>{const dx=B.x-A.x,dy=B.y-A.y,Ln=Math.hypot(dx,dy)||1,ex=Math.abs(dx/Ln)*A.w/2+Math.abs(dy/Ln)*A.R+o;return [A.x+dx/Ln*ex,A.y+dy/Ln*ex]};
 const seg=(P0,P1,q)=>{if(q<=0)return;g.save();g.strokeStyle=pal.글;g.lineWidth=8;g.lineCap='round';g.beginPath();g.moveTo(P0[0],P0[1]);g.lineTo(mix(P0[0],P1[0],q),mix(P0[1],P1[1],q));g.stroke();g.restore()};
 const diagramDraw=(s,t)=>{if(s.D.kind!=='스포트'){_d0(s,t);const bk=beatK(s,t),D_=s.D;if(bk&&D_.chips.length>1){const c=D_.chips[(D_.lit+bk.k+1)%D_.chips.length],q=bk.u<.12?mix(1,1.06,E(bk.u/.12)):mix(1.06,1,E(Math.min(1,(bk.u-.12)/.2)));chipD({...c,R:D_.r,rad:D_.radius,f:'800 '+D_.size+'px '+fam},true,1,1,q);FX.mark('노드불켜기');FX.mark('박자사건')}return}   /* 박자마다 칩 차례로 불켜기 */const D_=s.D;FX.spotlight(g,t,s.t[0]+.05,{items:D_.labels,pick:D_.pick,cols:D_.cols,font:`800 64px ${fam}`,ink:pal.글,acc:pal.강조,on:pal.강조위글,lift:s.tc-s.t[0]-.05,area:{x0:D_.area[0],x1:D_.area[1],y0:D_.y,y1:D_.y+D_.h}})};   // 엔진 FX.spotlight 를 조판 데이터 칸에 그대로
 const _d0=(s,t)=>{const D_=s.D,tc=s.tc,cs=D_.chips.map(c=>({...c,R:D_.r,rad:D_.radius,f:`800 ${D_.size}px ${fam}`})),lit=D_.lit,u=t-tc;
  const app=c=>Math.min(1,E((t-c.t0)/.15));if(cs.some(c=>t>=c.t0&&t<c.t0+.25))FX.mark('칩줄세우기');
  if(D_.kind==='격자'&&GRIDALT){const on=u>=0,dim=u>=.3?mix(1,.6,E((u-.3)/.25)):1;
   cs.forEach((c,k)=>{if(k===lit){const pk=u>=0&&u<.35?mix(.97,1,E((u-.1)/.25)):1;chipD(c,on,app(c),1,pk);if(u>=0&&u<.5){const q=E(u/.5);g.save();g.globalAlpha=1-q;g.strokeStyle=pal.강조;g.lineWidth=6;g.beginPath();g.roundRect(c.x-c.w/2-q*40,c.y-c.R-q*40,c.w+q*80,2*c.R+q*80,c.rad+q*40);g.stroke();g.restore();FX.mark('물결링')}}else chipD(c,false,app(c)*dim)});if(u>=.3&&u<.6)FX.mark('스포트라이트');return}   /* 물결링: 누른 칩 둘레로 테두리가 퍼지며 사라짐(감속, 넘침 없음) */
  if(D_.kind==='격자'){const fl=u>=0&&u<.3,sx=fl?Math.abs(Math.cos(Math.PI*E(u/.3))):1,on=u>=.15,dim=u>=.3?mix(1,.6,E((u-.3)/.25)):1;   // 카드뒤집기 + 스포트라이트(나머지 칩은 0.6 으로 가라앉음)
   cs.forEach((c,k)=>{if(k===lit){const pk=u>=0&&u<.35?mix(.97,1,E((u-.1)/.25)):1;chipD(c,on,app(c),sx,pk)}else chipD(c,false,app(c)*dim)});if(fl)FX.mark('카드뒤집기');if(u>=.3&&u<.6)FX.mark('스포트라이트');return}
  if(D_.kind==='짝'){const A=cs[0],B=cs[1],p=u<.1?0:E((u-.1)/.35);if(p>0){const a1=[A.x+A.w/2+18,A.y-28],b1=[B.x-B.w/2-18,B.y-28];
    if(epPAIR==='궤적선'){if(u<.5){FX.trail(g,t,tc+.1,.35,v=>[mix(a1[0],b1[0],v),A.y-Math.sin(v*Math.PI)*40],{color:pal.강조,r:14,n:18});FX.mark('궤적선')}g.save();g.strokeStyle=pal.글;g.lineWidth=6;g.setLineDash([14,12]);g.beginPath();g.moveTo(a1[0],A.y);g.lineTo(mix(a1[0],b1[0],p),A.y);g.stroke();g.restore()}   // 궤적선: 점이 꼬리를 남기며 날아가고 점선이 이어짐
    else{FX.curveArrow(g,a1[0],a1[1],b1[0],b1[1],p,{color:pal.글,w:10,head:30,bend:-50});FX.curveArrow(g,b1[0],B.y+28,a1[0],A.y+28,p,{color:pal.글,w:10,head:30,bend:-50});if(p<1)FX.mark('곡선화살표')}}
   const pk=u>=0&&u<.35?mix(.97,1,E((u-.1)/.25)):1;chipD(A,u>=0,app(A),1,pk);chipD(B,u>=.45,app(B));if(u>=.45&&u<.75)FX.mark('노드불켜기');return}
  // 삼각·잇기: 첫 칩에서 차례로 선이 이어지고 닿는 칩이 켜짐
  if(D_.kind==='삼각'&&epTRI==='별자리선긋기'&&u>=0){FX.constellation(g,t,tc+.1,{pts:[[cs[0].x,cs[0].y],[cs[1].x,cs[1].y],[cs[2].x,cs[2].y],[cs[0].x,cs[0].y]],color:pal.글});if(u<.7)FX.mark('별자리선긋기')}
  const order=D_.kind==='삼각'&&epTRI==='별자리선긋기'?[]:D_.kind==='삼각'?[[0,1],[1,2],[2,0]]:[...cs.keys()].sort((a,b)=>cs[a].x-cs[b].x).map((v,k,a)=>k?[a[k-1],v]:null).filter(Boolean);
  order.forEach(([i0,i1],k)=>{const q=E((u-.1-k*.18)/.25);if(q>0){seg(edgePt(cs[i0],cs[i1],18),edgePt(cs[i1],cs[i0],18),q);if(q<1)FX.mark(D_.kind==='삼각'?'삼각형그리기':'노드불켜기')}});
  cs.forEach((c,k)=>{const hit=k===lit?0:(order.findIndex(([a,b])=>b===k));const ton=k===lit?0:.1+(hit+1)*.18;const pk=k===lit&&u>=0&&u<.35?mix(.97,1,E((u-.1)/.25)):1;chipD(c,u>=ton,app(c),1,pk);if(k!==lit&&u>=ton&&u<ton+.3)FX.mark('노드불켜기')})};
  const sceneDraw=(s,t)=>{if(s.card&&s.card.wrap)card({...s.card,_now:1});if(s.D)diagramDraw(s,t);const k=!s.D&&s.tc!=null&&t>=s.tc&&t<s.tc+.35?mix(.97,1,E((t-s.tc-.1)/.25)):1,bk=beatK(s,t);
   const P=s.punch;if(P&&t>=s.pb&&t<s.pe){const u2=t-s.pb-PH,sc=u2<0?P.S:u2<PS1?mix(P.S,Math.min(P.S,PMID),E(u2/PS1)):mix(Math.min(P.S,PMID),1,E((u2-PS1)/PS2)),qy=u2<0?0:u2<PS1?.6*E(u2/PS1):.6+.4*E((u2-PS1)/PS2),yy=mix(P.by,P.cy,qy);   /* 크게 꽂힘 0.12 → 빠르게 1.25배 0.12 → 제목 자리로 부드럽게 0.2(관문 균형 리듬은 0.4초 넘게 이어질 때만 막음) */const xx=mix(P.bx,P.cx,qy);g.save();g.translate(xx,yy);g.scale(sc,sc);g.translate(-P.cx,-P.cy);s.TW.filter(o=>o.p0).forEach(o=>TX(o,o.t,o.x,o.y));g.restore();FX.mark('훅직격')}   /* 첫 박자 대형 펀치 → 제목 자리 안착 */
   s.TW.forEach(o=>{if(P&&o.p0&&t>=s.pb&&t<s.pe)return;if(P&&o.p0&&t>=s.pe){TX(o,o.t,o.x,o.y);return}
    if(s.dig&&o.role==='부'&&/\d/.test(o.t)){const q=E((t-o.t0)/.6),rr=bk&&bk.k%2===1&&bk.u<.3?E(bk.u/.3):1;const pool=s.dig==='슬롯롤링'?'0123456789':'자축인묘진사오미신유술해';   /* K-405: 문자스크램블 굴림 글자를 한글 띠 글자로(K-232 '띠·글자는 한글' 관문이 굴리는 중 한자를 막음) */const tq=Math.min(q,rr);TX(o,tq<1?scr(o.t,tq,pool):o.t,o.x,o.y,Math.min(1,E((t-o.t0)/.2)));if(q<1)FX.mark(s.dig);if(rr<1)FX.mark('박자사건');return}fade(o,t)});
   if(!s.card)return;const c=s.card,cx=(c.x0+c.x1)/2,cy=(c.y0+c.y1)/2;
   if(s.trn==='연속변형'&&t<s.t[0]+FLY){morphCard(c,s.fromRect,E((t-s.t[0])/FLY));return}   /* K-405: 늘어나는 카드는 연속 변형 장면에서만 */
  if(s.rev==='카드뒤집기'&&s.tc!=null&&t>=s.tc+.1&&t<s.tc+.5){const u=(t-s.tc-.1)/.4,sx=Math.abs(Math.cos(Math.PI*ES(u)));g.save();g.translate(cx,cy);g.scale(Math.max(.02,sx),1);g.translate(-cx,-cy);card(c);if(u>=.5)cardBody(s,t);g.restore();FX.mark('카드뒤집기');return}
  press(cx,cy,k,()=>{card(c);cardBody(s,t);
    if(bk&&!(s.D&&s.D.chips.length>1)&&s.CWs.length){const o=s.CWs[(bk.k+1)%s.CWs.length],q=E(Math.min(1,bk.u/.2));g.save();g.fillStyle=pal.강조;g.fillRect(o.x,o.bot+8,o.w*q,6);g.restore();FX.mark('박자사건')}});if(k<1)FX.mark('카드누름')};   /* 박자마다 형광 밑줄이 다음 어절로 */
 /* K-405: 장면 전환 — 클립 전환(아이리스·대각선와이프·점매치컷·원와이프)은 0.35초 동안 새 장면 글·카드를 모양 안에서만 그리고(바탕은 첫 프레임에 새 판 색, K-291),
    가장자리에 강조색 표식(아이리스 링·점매치컷 점·사선 띠 선)을 얹는다. 연속변형·풀백리빌은 카메라 플라이인(0.28초·최대 1.35배, K-379 승인값) */
 const transDraw=(s,t)=>{const u=(t-s.t[0])/TRW;if(u<0||u>=1||!['아이리스','대각선와이프','점매치컷','원와이프'].includes(s.trn)){sceneDraw(s,t);return}
  const q=EW(u),o=s.trn==='원와이프'&&s.card?[(s.card.x0+s.card.x1)/2,(s.card.y0+s.card.y1)/2]:s.from,r=mix(s.trn==='점매치컷'?14:0,2300,q),d=mix(-1100,2200,q);
  g.save();g.beginPath();if(s.trn==='대각선와이프'){g.moveTo(-200,-200);g.lineTo(d,-200);g.lineTo(d-1100,2200);g.lineTo(-200,2200);g.closePath()}else g.arc(o[0],o[1],r,0,7);g.clip();sceneDraw(s,t);g.restore();
  g.save();g.strokeStyle=pal.강조;g.fillStyle=pal.강조;g.globalAlpha=1-q;
  if(s.trn==='대각선와이프'){g.lineWidth=12;g.beginPath();g.moveTo(d,-200);g.lineTo(d-1100,2200);g.stroke()}
  else if(s.trn==='점매치컷'){g.globalAlpha=1;if(u<.25){g.beginPath();g.arc(o[0],o[1],mix(26,14,ES(u/.25)),0,7);g.fill()}else{g.globalAlpha=1-q;g.lineWidth=6;g.beginPath();g.arc(o[0],o[1],r,0,7);g.stroke()}}
  else{g.lineWidth=8;g.beginPath();g.arc(o[0],o[1],r,0,7);g.stroke()}
  g.restore();FX.mark(s.trn)};
 const thOf=t=>{if(t<L.cover.t[1])return TH.length>1?1:0;const j=SC.findIndex(q=>t>=q.t[0]&&t<q.t[1]);return j<0?0:j%TH.length};   // 표지 = 반전 판, 장면 = 기본/반전 번갈이, 끝 장면 = 기본 판
 function draw(t){g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;
  const s=SC.find(q=>t>=q.t[0]&&t<q.t[1]);setTh(thOf(t));g.fillStyle=pal.배경;g.fillRect(0,0,1080,1920);if(t<L.cover.t[1])UIK.coverPhoto(g,(U.배경||['#0D0D10'])[0]);/* 표지 사진(있을 때만) · 바탕은 장면 첫 프레임에 새 판 색으로 바로 바뀜(전환 효과는 글·카드·칩에만 — 두 판 색이 섞인 띠는 K-291 관문이 막음) */
  const z=zoomAt(s,t);g.save();if(z>1.0001){g.translate(ZC[0],ZC[1]);g.scale(z,z);g.translate(-ZC[0],-ZC[1]);FX.mark('켄번즈')}
  if(t<L.cover.t[1]){const H=L.cover;[[H.hook,'글'],[H.sub,'부']].forEach(([b,ck])=>{if(b)lines(b,b.y,CW[0],cw,ck).forEach(LN)});FX.mark('훅직격')}   // 표지: 첫 프레임부터 그대로(K-325)
   else if(s){const fu=(t-s.t[0])/FLY,pb=s.trn==='풀백리빌';if(fu<1&&s.card&&(pb||s.trn==='연속변형')){const fc=pb?s.from:[(s.card.x0+s.card.x1)/2,(s.card.y0+s.card.y1)/2],z2=mix(FLYZ,1,(pb?EL:E)(fu));g.save();g.translate(fc[0],fc[1]);g.scale(z2,z2);g.translate(-fc[0],-fc[1]);sceneDraw(s,t);g.restore();FX.mark('카메라줌');if(pb)FX.mark('풀백리빌')}else transDraw(s,t)}   /* 전환 카메라 플라이인(대표 승인: 전환 0.28초만 1.03 넘게, 안착 뒤엔 조판 그대로) */
  else if(t>=C.t[0]){const dc=t-C.tc,b=C.btn,bcx=b.x0+b.w/2,bcy=b.y0+b.h/2;
    const pq=dc>=1&&dc<1.32?mix(((UL.펀치||{}).확대||1.06),1,E((dc-1)/.32)):1;if(C.card&&C.card.wrap)card({...C.card,_now:1});g.save();if(pq!==1){const qy=C.q.y+C.q.h/2;g.translate(L.cx,qy);g.scale(pq,pq);g.translate(-L.cx,-qy);FX.mark('스냅펀치')}C.QW.forEach(LN);g.restore();
    if(C.card){if(t<C.t[0]+FLY)morphCard(C.card,C.fromRect,E((t-C.t[0])/FLY));else{card(C.card);C.CWs.forEach(o=>fade(o,t))}}
    /* 끝 단추(대표 11/28): 누름 → 스피너로 줄어듦 → '✓ 저장 완료' 칩으로 펼쳐짐 */
    const DN=b.done,k=dc>=0&&dc<.35?mix(.97,1,E((dc-.1)/.25)):1,q1=E((dc-.1)/.25),q2=E((dc-.7)/.3),bw=dc<.1?b.w:(dc<.7?mix(b.w,b.h,q1):mix(b.h,DN?DN.w:b.w,q2));
    press(bcx,bcy,k,()=>{g.save();g.fillStyle=pal.강조;g.beginPath();g.roundRect(bcx-bw/2,b.y0,bw,b.h,b.h/2);g.fill();g.restore()});if(dc>=0&&dc<1)FX.mark('버튼상태전환');
    const lw=lines(b.label,b.y0+32,CW[0],cw,'강조위글');
    if(dc<.1)press(bcx,bcy,k,()=>lw.forEach(LN));
    else if(dc<.7){g.save();g.strokeStyle=pal.강조위글;g.lineWidth=10;g.lineCap='round';const a0=dc*12;g.beginPath();g.arc(bcx,bcy,b.h*.26,a0,a0+4.2);g.stroke();g.restore();FX.mark('컴포넌트모핑')}
    else if(DN){const l=DN.label.lines[0],tw=l.ix[1]-l.ix[0],tot=DN.check+DN.gap+tw,x0=bcx-tot/2,ck=DN.check,a=E((dc-.85)/.2),cp=E((dc-.75)/.25);
     g.save();g.strokeStyle=pal.강조위글;g.lineWidth=10;g.lineCap='round';g.lineJoin='round';const P0=[x0+.08*ck,bcy+.02*ck],P1=[x0+.38*ck,bcy+.3*ck],P2=[x0+.95*ck,bcy-.32*ck];g.beginPath();g.moveTo(P0[0],P0[1]);
     if(cp<.45){const f=cp/.45;g.lineTo(mix(P0[0],P1[0],f),mix(P0[1],P1[1],f))}else{g.lineTo(P1[0],P1[1]);const f=(cp-.45)/.55;g.lineTo(mix(P1[0],P2[0],f),mix(P1[1],P2[1],f))}g.stroke();g.restore();
     g.save();g.globalAlpha=a;g.font=fnt(DN.label);g.fillStyle=pal.강조위글;g.textAlign='left';g.textBaseline='alphabetic';g.fillText(l.t,x0+ck+DN.gap-l.ix[0],bcy+(l.base-(l.ink[0]+l.ink[1])/2));g.restore();if(cp<1)FX.mark('컴포넌트모핑')}}   /* ✓ 는 선으로 그림(글꼴에 없는 글자 대신) */
  g.restore();
  const path=CUR.map(p=>{const q=SC.find(x=>p.t>=x.t[0]&&p.t<x.t[1]),zz=zoomAt(q,p.t);return {...p,x:ZC[0]+(p.x-ZC[0])*zz,y:ZC[1]+(p.y-ZC[1])*zz}});
  FX.layerBG(g,()=>FX.cursor(g,t,{path,color:pal.글,edge:pal.배경}));if(CUR.length&&t>=CUR[0].t)FX.mark('마우스커서');
  FX.frame(g,Object.assign({ai:D['정월']===true?FX.BRAND.ai:''},pal.액자||PR.액자||{}))}
 window.seek=t=>draw(Math.min(t,DUR-.001));draw(0);return {CUR,acts}};
FX.LIST=Object.assign(FX.LIST||{},{'카드누름':'커서가 앱 카드 가운데를 누르면 0.1초 0.97배로 눌림(조판 엔진 카드)','버튼상태전환':'커서가 끝 단추를 누르면 눌림 → 로더 → 완료','훅직격':'표지 훅이 첫 프레임부터 화면 가득(K-325)','타자기':'커서가 카드를 누르면 풀이가 한 자씩 쳐지고 강조색 캐럿이 따라감(조판 좌표 그대로)','노드불켜기':'선이 닿는 차례로 칩이 켜짐(기존 릴스 조판 띠삼각변신)','박자사건':'배정 BGM 박자마다 작은 사건(칩 불켜기·형광 밑줄 이동·숫자 다시 굴림) — 0.5초 정지 금지(모션 100개 공통 원칙)'});
FX.LIST=Object.assign(FX.LIST||{},{'탭전환':'커서가 탭을 누르면 선택 표시가 미끄러짐(UI 프리셋)','태그칩래핑':'커서가 칩을 차례로 눌러 켬(UI 프리셋)','넘버롤링':'커서가 재생 단추를 누르면 숫자가 굴러 맞춰짐(UI 프리셋)',
 '관계잇기':'커서가 항목을 차례로 누르면 선이 이어짐(UI 프리셋)','마커드래그':'커서가 낱말을 끌면 형광 마커가 칠해짐(UI 프리셋)','커서타이핑':'커서가 입력칸을 누르면 글이 쳐짐(UI 프리셋)','무늬반전':'반전·경고 1컷 0.18초 무늬(UI 프리셋 예외)'});
})();

'use strict';
const $=s=>document.querySelector(s),cv=$('#scr'),g=cv.getContext('2d');g.imageSmoothingEnabled=false;
const INK='#282838',W='#f8f8f8',RED='#d83830',GOLD='#f8c848',TX='#585860',SH='#d0d0c8';
const img=new Image();
// ---------- layout
function fit(){const tall=innerWidth<720&&innerHeight>innerWidth;document.body.classList.toggle('tall',tall);
 const u=tall?1:Math.max(.7,Math.min((innerWidth-24)/400,(innerHeight-(innerHeight<460?24:110))/212,3.2));const r=document.documentElement.style;r.setProperty('--u',u+'px');
 document.querySelectorAll('.grp').forEach(e=>e.style.setProperty('--b',(tall?Math.min((innerWidth-40)/(e.classList.contains('ss')?170:135),3.4):u)+'px'))}
addEventListener('resize',fit);fit();
// ---------- input
const held=new Set(),order=[];let hits=[];
function press(k){if(held.has(k))return;held.add(k);if('udlr'.includes(k))order.push(k);hits.push(k);const b=$(`[data-k="${k}"]`);b&&b.classList.add('on')}
function release(k){held.delete(k);const i=order.indexOf(k);if(i>=0)order.splice(i,1);const b=$(`[data-k="${k}"]`);b&&b.classList.remove('on')}
const KEY={ArrowUp:'u',ArrowDown:'d',ArrowLeft:'l',ArrowRight:'r',w:'u',s:'d',a:'l',d:'r',z:'A',' ':'A',x:'B',Backspace:'B',Enter:'START',m:'SELECT'};
const keyOf=e=>KEY[e.key.length===1?e.key.toLowerCase():e.key];
addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;const k=keyOf(e);if(!k)return;
 const b=document.activeElement;if((e.key===' '||e.key==='Enter')&&b&&(b.tagName==='A'||b.dataset.k))return;e.preventDefault();if(!e.repeat)press(k)});
addEventListener('keyup',e=>{const k=keyOf(e);k&&release(k)});
addEventListener('blur',()=>[...held].forEach(release));
const ptr=new Map();
document.querySelectorAll('button').forEach(b=>{
 b.addEventListener('pointerdown',e=>{e.preventDefault();ptr.set(e.pointerId,b.dataset.k);press(b.dataset.k)});
 b.addEventListener('click',e=>{if(e.detail===0){press(b.dataset.k);setTimeout(()=>release(b.dataset.k),140)}})});
addEventListener('pointermove',e=>{const k=ptr.get(e.pointerId);if(!k||!'udlr'.includes(k))return; // slide across the D-pad
 const el=document.elementFromPoint(e.clientX,e.clientY),n=el&&el.dataset&&el.dataset.k;if(n&&n!==k&&'udlr'.includes(n)){release(k);press(n);ptr.set(e.pointerId,n)}});
for(const t of['pointerup','pointercancel'])addEventListener(t,e=>{const k=ptr.get(e.pointerId);if(k){release(k);ptr.delete(e.pointerId)}});
cv.addEventListener('pointerdown',()=>{press('A');setTimeout(()=>release('A'),120)});
// ---------- sound (off until asked for)
let ac=null,snd=false;
function beep(f,t=.06,ty='square',v=.04){if(!snd||!ac)return;const o=ac.createOscillator(),a=ac.createGain();o.type=ty;o.frequency.value=f;a.gain.setValueAtTime(v,ac.currentTime);a.gain.exponentialRampToValueAtTime(.0001,ac.currentTime+t);o.connect(a).connect(ac.destination);o.start();o.stop(ac.currentTime+t)}
// ---------- drawing
const spr=(n,x,y,h)=>{const a=ATLAS[n];if(h===undefined)h=a[3];if(h>0)g.drawImage(img,a[0],a[1],a[2],h,Math.round(x),Math.round(y),a[2],h)};
const rect=(x,y,w,h,c)=>{g.fillStyle=c;g.fillRect(x,y,w,h)};
const frame=(x,y,w,h,...c)=>c.forEach((k,i)=>{rect(x+i+1,y+i,w-2*i-2,h-2*i,k);rect(x+i,y+i+1,w-2*i,h-2*i-2,k)});
const tw=s=>[...s].reduce((n,c)=>n+(FONT[c]||FONT['?']).length+1,-1);
function text(s,x,y,c=TX,sh=SH,al='l'){if(al==='c')x-=tw(s)>>1;if(al==='r')x-=tw(s);
 for(const p of[0,1]){if(!p&&!sh)continue;g.fillStyle=p?c:sh;let X=x;for(const ch of s){for(const b of FONT[ch]||FONT['?']){for(let r=0;r<8;r++)if(b>>r&1){if(p)g.fillRect(X,y+r,1,1);else{g.fillRect(X+1,y+r,1,2);g.fillRect(X,y+r+1,1,1)}}X++}X++}}}
const cursor=(x,y)=>{for(let i=0;i<4;i++)rect(x+i,y+i,1,7-2*i,INK)};
// ---------- state
let T=0,mode='title',wipe=0,wipeTo=null,talk=null,seen=false,won=0;
const pl={x:5,y:5,px:80,py:80,d:'d',mv:0,step:0};
const URLS={FAULT:'https://github.com/PruvCode/faultline',TRACE:'https://github.com/PruvCode/Trace',SIH:'https://github.com/PruvCode/sih26162-industrial-thermal-intelligence-v2deploy',POLAR:'https://polarsphere-360.vercel.app',RUBARU:'https://rubaruiiitkalyani.live/'};
const SIGNS=[
 {x:3,y:6,t:[['FAULTLINE: finds the step where','your AI agent went wrong.']],u:'FAULT'},
 {x:8,y:6,t:[['TRACE: local-first memory','for AI coding agents.']],u:'TRACE'},
 {x:13,y:6,t:[['SIH26162: finds industrial fires','in NASA satellite data.']],u:'SIH'},
 {x:5,y:9,t:[["POLARSPHERE 360: India's polar",'science, open to explore.']],u:'POLAR'},
 {x:15,y:9,t:[['RUBARU: the student-led','community of IIIT Kalyani.']],u:'RUBARU'}];
const solid=new Set();const add=(x,y)=>solid.add(x+','+y);
for(let x=0;x<MAP[0];x++){add(x,0);add(x,MAP[1]-1);add(x,MAP[1]-2)}for(let y=0;y<MAP[1];y++){add(0,y);add(MAP[0]-1,y);add(MAP[0]-2,y)}
for(let x=2;x<=8;x++)for(let y=1;y<=4;y++)add(x,y);
for(let x=8;x<=13;x++)for(let y=9;y<=11;y++)add(x,y);
add(15,5);add(17,5);add(15,6);add(17,6);add(10,6);SIGNS.forEach(s=>add(s.x,s.y));
for(const[n,x,y]of OBJ)if(n==='tree')add(Math.round((x+8)/16),Math.floor((y+36)/16));else if(n==='lan')add(Math.round(x/16),Math.floor((y+20)/16));
const grass=new Set(GRASS.map(String));for(const c of grass)solid.delete(c);for(const c of['16,4','16,5','16,6','16,7'])solid.delete(c);
const D={u:[0,-1],d:[0,1],l:[-1,0],r:[1,0]};
function say(pages,done){talk={p:pages,i:0,n:0,done,yes:null};$('#live').textContent=pages.map(p=>p.join(' ')).join(' ')}
function ask(pages,cb){say(pages);talk.ask=cb;talk.sel=0}
function go(m){wipe=1;wipeTo=m}
function interact(){const[dx,dy]=D[pl.d],x=pl.x+dx,y=pl.y+dy;
 if(x===10&&y===6)return say(won?[['SENSEI: You beat it! Now every','chat can pick up the last one.']]:[['SENSEI: AI agents forget it all','when the chat ends...'],['SENSEI: FORGETSUNE hides in the','tall grass, past the torii gate.']]);
 const s=SIGNS.find(s=>s.x===x&&s.y===y);
 if(s)return ask([...s.t,['Open it in a new tab?','']],()=>open(URLS[s.u],'_blank','noopener'));
 if(y===4&&(x===5||x===6)&&pl.d==='u')return say([['Welcome to the dojo of PRUTHVI,','a developer in Bengaluru.'],['Read the five signs around town','to see what I have built!']]);
 if(x>=8&&x<=13&&y===9)say([['A koi swims by. It remembers you.','']])}
function world(){
 const moving=pl.mv>0;
 if(!moving&&!talk&&!wipe){
  if(hits.includes('A'))interact();
  const k=order[order.length-1];
  if(!talk&&k){const turn=pl.d!==k;pl.d=k;const[dx,dy]=D[k],x=pl.x+dx,y=pl.y+dy;
   if(turn&&!pl.was){pl.wait=5}
   if(pl.wait>0)pl.wait--;else if(!solid.has(x+','+y)){pl.x=x;pl.y=y;pl.mv=16}else pl.step+=.5;pl.was=1}else{pl.was=0;pl.wait=0}}
 if(pl.mv>0){const[dx,dy]=D[pl.d];pl.mv-=held.has('B')?2:1;if(pl.mv<0)pl.mv=0;pl.px=pl.x*16-dx*pl.mv;pl.py=pl.y*16-dy*pl.mv;pl.step+=held.has('B')?2:1;
  if(!pl.mv&&grass.has(pl.x+','+pl.y)){beep(180,.03,'triangle');if(!seen||Math.random()<.13){seen=true;pl.ex=36;beep(880,.1);beep(1320,.2)}}}
 if(pl.ex>0&&!--pl.ex){startBattle();go('battle')}
 const cx=Math.max(0,Math.min(MAP[0]*16-240,pl.px+8-120))|0,cy=Math.max(0,Math.min(MAP[1]*16-160,pl.py+8-80))|0;
 g.save();g.translate(-cx,-cy);spr((T>>5)&1?'map1':'map0',0,0);
 const f=pl.d+(pl.mv||pl.step%16?(pl.step>>3)%4:0);if(!pl.mv&&!order.length)pl.step=0;
 const list=[...OBJ.map(([n,x,y])=>[y+ATLAS[n][3],n,x,y]),[107,'sensei',160,87],...SIGNS.map(s=>[s.y*16+15,'sign',s.x*16-1,s.y*16-3]),[pl.py+15,pl.mv||pl.step?f:pl.d+'0',pl.px,pl.py-7]].sort((a,b)=>a[0]-b[0]);
 for(const[b,n,x,y]of list){if(n.length===2||n==='sensei'){g.fillStyle='rgba(32,96,72,.45)';g.fillRect(Math.round(x)+3,b-3,10,3)}spr(n,x,y)}
 if(grass.has(pl.x+','+pl.y)&&!pl.mv)spr('tall',pl.px,pl.py+8);
 if(pl.ex>0){frame(pl.px+3,pl.py-26,11,17,INK,W);text('!',pl.px+8,pl.py-21,RED,null,'c')}
 g.restore();petals()}
function petals(){for(let i=0;i<9;i++){const x=((i*53-T*(.4+i%2*.2))%260+260)%260-10,y=(i*37+T*(.3+i%2*.3))%176-8;rect(x|0,y|0,3,2,'#ffd8e0')}}
function talkBox(){if(!talk)return;const t=talk,p=t.p[t.i],L=p[0].length+p[1].length,last=t.i===t.p.length-1;if(t.fresh===undefined){t.fresh=1;hits=[]}
 t.n+=held.has('A')?2:.75;const full=t.n>=L;
 frame(3,116,234,42,'#4878a0','#4878a0','#a8d0e0','#a8d0e0',W);text(p[0].slice(0,t.n|0),15,125);text(p[1].slice(0,Math.max(0,(t.n|0)-p[0].length)),15,139);
 if(T%5===0&&!full)beep(520+(T%3)*40,.02);
 if(!full){if(hits.includes('A')||hits.includes('B'))t.n=L;return}
 if(last&&t.ask){frame(180,80,54,34,'#4878a0','#a8d0e0',W);text('YES',198,86);text('NO',198,100);cursor(189,86+t.sel*14);
  if(hits.includes('u')||hits.includes('d')){t.sel^=1;beep(660)}
  if(hits.includes('A')){const y=t.sel===0,cb=t.ask;talk=null;hits=[];if(y)cb()}else if(hits.includes('B')){talk=null;hits=[]}return}
 if((T>>4)&1){rect(221,143,7,1,RED);rect(222,144,5,1,RED);rect(223,145,3,1,RED);rect(224,146,1,1,RED)}
 if(hits.includes('A')||hits.includes('B')){beep(700,.03);if(last){const d=t.done;talk=null;hits=[];d&&d()}else{t.i++;t.n=0;hits=[]}}}
// ---------- battle
let b;
const MOVES=[['RECALL',22,'It brings back the last chat!'],['INDEX',16,'The whole codebase is mapped!'],['GRAPH',18,'Every call and import is linked!'],['RECORD',0,'Decision saved. ATTACK rose!']];
const FOE=[['FORGET',11,'A detail slipped away...'],['CONTEXT WIPE',15,'So many tokens wasted...'],['FOX FIRE',9,'']];
function startBattle(){b={hp:64,fhp:64,sh:64,sf:64,atk:1,sel:0,menu:null,q:[],msg:null,n:0,slash:-1,hit:0,phit:0,faint:0,lun:0,herbs:2,intro:40};
 bmsg('Wild FORGETSUNE appeared!',"It eats your agents' context!");bdo(()=>{b.menu='main';b.sel=0})}
const bmsg=(a,c='')=>b.q.push({m:[a,c]}),bdo=f=>b.q.push({f}),bwait=n=>b.q.push({w:n});
function foeTurn(){if(b.fhp<=0){bdo(()=>{b.faintOn=1;beep(200,.5,'sawtooth')});bwait(45);bmsg('FORGETSUNE fainted!','The next chat remembers.');bdo(()=>{won++;go('world')});return}
 const[n,d,t]=FOE[Math.random()*3|0];bmsg('Foe FORGETSUNE used',n+'!');bdo(()=>{b.phit=24;b.hp=Math.max(0,b.hp-d+(Math.random()*4|0));beep(120,.2,'sawtooth')});bwait(40);if(t)bmsg(t);
 bdo(()=>{if(b.hp<=0){bmsg('PRUVCODE lost the thread...','Sensei carried you home.');bdo(()=>{Object.assign(pl,{x:10,y:7,px:160,py:112,d:'u',mv:0});go('world')})}else{b.menu='main';b.sel=0}})}
function attack(i){const[n,d,t]=MOVES[i];b.menu=null;bmsg('PRUVCODE used '+n+'!');
 if(d){bdo(()=>{b.slash=0;b.lun=20;beep(900,.12,'sawtooth')});bwait(24);bdo(()=>{b.hit=24;b.fhp=Math.max(0,b.fhp-Math.round((d+Math.random()*5)*b.atk));beep(240,.15)});bwait(44)}else bdo(()=>{b.atk=Math.min(2,b.atk+.4);beep(500,.1);beep(750,.2)});
 bmsg(t,'');bdo(foeTurn)}
function hud(x,y,w,n,hp,nums){const h=nums?37:28;frame(x+2,y+2,w,h,'#78986f');frame(x,y,w,h,'#485850','#485850','#f8f8d8');text(n,x+8,y+5,'#404048','#d8d0b0');text('Lv26',x+w-7,y+5,'#404048','#d8d0b0','r');
 const bx=x+w-72;frame(bx-14,y+16,78,7,'#485850');text('HP',bx-12,y+16,GOLD,null);rect(bx+2,y+18,60,3,'#c8c8b8');const r=hp/64;rect(bx+2,y+18,Math.ceil(60*r),3,r>.5?'#58d080':r>.2?'#f8c038':'#f05038');if(nums)text(Math.ceil(hp)+'/ 64',x+w-7,y+26,'#404048','#d8d0b0','r')}
function battle(){const c=b;if(c.intro>0)c.intro--;const s=c.intro*4;
 for(const[k,t]of[['sh','hp'],['sf','fhp']])c[k]+=Math.sign(c[t]-c[k])*Math.min(.8,Math.abs(c[t]-c[k]));
 if(c.faintOn&&c.faint<72)c.faint+=2;const bob=(T>>4)&1;
 spr('bbg',0,0);if(c.faint<72&&!(c.hit>0&&(c.hit>>2)&1))spr('fox',142+s,1+c.faint+(c.faint?0:bob),72-c.faint);if(c.hit>0)c.hit--;
 if(c.slash>=0){for(let i=0;i<3;i++){const t=(c.slash>>2)-i;if(t>=0&&t<4){const L=[18,44,62,62][t],o=[0,0,8,34][t];for(let k=o;k<L;k++){rect(194+i*16-k-2,3+k-2,5,5,INK)}for(let k=o;k<L;k++){rect(194+i*16-k-1,3+k-1,3,3,W);rect(194+i*16-k,3+k,1,1,'#78e8f0')}}}if(++c.slash>28)c.slash=-1}
 const sk=c.phit>0?((c.phit>>1)&1?3:-3):0;if(c.phit>0)c.phit--;if(c.lun>0)c.lun--;spr('back',12-s+sk+Math.min(c.lun,20-c.lun)*1.6,41-bob);
 if(!c.intro){hud(8,4,112,'FORGETSUNE',c.sf);hud(122,75,112,'PRUVCODE',c.sh,1)}
 rect(0,113,240,47,INK);frame(2,115,236,43,GOLD,GOLD,'#384880','#384880','#305870');
 if(wipe)return;
 if(c.menu){const it=c.menu==='moves'?MOVES.map(m=>m[0]):['FIGHT','HERB x'+c.herbs,'PARTY','RUN'];frame(4,117,232,39,'#787090','#787090',W);
  it.forEach((t,i)=>text(t,22+(i%2)*70,124+(i>>1)*15,'#404048'));cursor(14+(c.sel%2)*70,124+(c.sel>>1)*15);rect(160,119,2,35,'#787090');
  if(c.menu==='moves'){text('POWER',168,124,'#404048');text(MOVES[c.sel][1]?''+MOVES[c.sel][1]:'UP',228,124,'#404048',SH,'r');text('TYPE/TRACE',168,139,'#404048')}else{text('What will',168,124,'#404048');text('you do?',168,139,'#404048')}
  for(const h of hits){const o=c.sel;if(h==='l'||h==='r')c.sel^=1;if(h==='u'||h==='d')c.sel^=2;if(o!==c.sel)beep(660,.03);
   if(h==='B'&&c.menu==='moves'){c.menu='main';c.sel=0}
   else if(h==='A'){beep(880,.04);if(c.menu==='moves')attack(c.sel);else if(c.sel===0){c.menu='moves';c.sel=0}
    else{const q=c.sel;c.menu=null;if(q===1){if(c.herbs){c.herbs--;bmsg('PRUVCODE drank green tea!');bdo(()=>{c.hp=Math.min(64,c.hp+30)});bwait(40);bdo(foeTurn)}else{bmsg('No herbs left!');bdo(()=>{c.menu='main'})}}
     else if(q===2){bmsg('PARTY: TRACE, FAULTLINE,','SIH26162, RUBARU,');bmsg('and POLARSPHERE 360!');bdo(()=>{c.menu='main'})}else{bmsg('Got away safely!');bdo(()=>go('world'))}}break}}
  return}
 if(!c.msg){while(c.q.length){const e=c.q[0];if(e.w){if(--e.w<=0)c.q.shift();return}c.q.shift();if(e.f){const rest=c.q;c.q=[];e.f();c.q.push(...rest);if(c.menu||wipe)return}else{c.msg=e.m;c.n=0;$('#live').textContent=e.m.join(' ');break}}if(!c.msg)return}
 const m=c.msg,L=m[0].length+m[1].length;c.n+=.9;text(m[0].slice(0,c.n|0),14,124,W,'#283058');text(m[1].slice(0,Math.max(0,(c.n|0)-m[0].length)),14,138,W,'#283058');
 if(c.n>=L){if((T>>4)&1){rect(222,143,7,1,RED);rect(223,144,5,1,RED);rect(224,145,3,1,RED)}if(hits.includes('A')||hits.includes('B')||c.n>L+110)c.msg=null}else if(hits.includes('A')||hits.includes('B'))c.n=L}
// ---------- loop
function title(){spr('title',0,0);petals();rect(0,141,240,19,INK);if((T>>5)%2===0)text('PRESS START',120,147,W,null,'c');if(!wipe&&(hits.includes('START')||hits.includes('A'))){beep(660,.1);beep(990,.25);go('world')}}
function tick(){T++;
 if(hits.includes('SELECT')){snd=!snd;if(snd){ac=ac||new AudioContext();ac.resume();beep(880,.12)}note=90}
 if(hits.includes('START')&&mode==='world'&&!talk&&!wipe&&!pl.mv&&!pl.ex)say([['Signs: my projects. Grass: battle!','Hold B to run. SELECT: sound.']]);
 ({title,world,battle})[mode]();if(mode==='world')talkBox();
 if(note>0){note--;frame(4,4,66,14,INK,W);text(snd?'SOUND ON':'SOUND OFF',37,7,INK,null,'c')}
 if(wipe){const h=wipeTo?wipe*5:(17-wipe)*5;rect(0,0,240,h,INK);rect(0,160-h,240,h,INK);if(++wipe>16){if(wipeTo){mode=wipeTo;wipeTo=null;wipe=1}else{wipe=0}}}
 hits=[]}
let note=0,lastT=0,acc=0;
function loop(t){acc+=Math.min(100,t-lastT);lastT=t;while(acc>=1000/60){tick();acc-=1000/60}requestAnimationFrame(loop)}
img.onload=()=>requestAnimationFrame(t=>{lastT=t;loop(t)});img.src='atlas.png';

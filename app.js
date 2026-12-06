const PRICES = { oneApp: 790, bundle5: 1990 };
const tg = window.Telegram && window.Telegram.WebApp ? window.Telegram.WebApp : null;
if(tg){ tg.expand(); tg.setHeaderColor('#0d0d0f'); tg.setBackgroundColor('#0d0d0f'); }
let sec='apps', cat='all', bMode=false, picked=[];

const DB=[
  {s:'apps',n:'Сбербанк',id:'Sber',c:'bank',i:'С',bg:'linear-gradient(135deg,#21a038,#00d959)'},
  {s:'apps',n:'Т-Банк',id:'TBank',c:'bank',i:'Т',bg:'linear-gradient(135deg,#ffdd2d,#ffb800)',tc:'#000'},
  {s:'apps',n:'Альфа-Банк',id:'Alfa',c:'bank',i:'А',bg:'linear-gradient(135deg,#ef3124,#b81409)'},
  {s:'apps',n:'ВТБ Банк',id:'VTB',c:'bank',i:'ВТБ',bg:'linear-gradient(135deg,#002882,#0062ff)'},
  {s:'apps',n:'ChatGPT',id:'ChatGPT',c:'ai',i:'AI',bg:'linear-gradient(135deg,#10a37f,#066e54)'},
  {s:'apps',n:'ВКонтакте',id:'VK',c:'msg',i:'VK',bg:'linear-gradient(135deg,#0077ff,#0051cc)'},
  {s:'apps',n:'TikTok',id:'TikTok',c:'msg',i:'TT',bg:'linear-gradient(135deg,#252529,#09090b)'},
  {s:'apps',n:'CapCut',id:'CapCut',c:'ai',i:'CC',bg:'linear-gradient(135deg,#2c2c30,#121214)'},
  {s:'apps',n:'Авито',id:'Avito',c:'srv',i:'АВ',bg:'linear-gradient(135deg,#00aaff,#965eeb)'},
  {s:'apps',n:'Озон Банк',id:'Ozon',c:'bank',i:'OZ',bg:'linear-gradient(135deg,#005bff,#003bb3)'},
  {s:'apps',n:'Яндекс Go',id:'YandexGo',c:'srv',i:'Go',bg:'linear-gradient(135deg,#ffcc00,#ff9900)',tc:'#000'},
  {s:'apps',n:'Wildberries',id:'WB',c:'srv',i:'WB',bg:'linear-gradient(135deg,#cb11ab,#7b0967)'},
  {s:'apps',n:'Макс',id:'Max',c:'msg',i:'M',bg:'linear-gradient(135deg,#ff2d55,#b80028)'},
  {s:'apps',n:'Газпромбанк',id:'GPB',c:'bank',i:'ГПБ',bg:'linear-gradient(135deg,#1c3f95,#0d2259)'},
  {s:'apps',n:'2ГИС',id:'2GIS',c:'srv',i:'2ГИС',bg:'linear-gradient(135deg,#19b000,#0f6e00)'},
  {s:'apps',n:'Россельхоз',id:'RSHB',c:'bank',i:'РСХБ',bg:'linear-gradient(135deg,#2e7d32,#174719)'},
  {s:'codes',n:'Apple Gift Cards',id:'Apple1000',c:'code',i:'',bg:'#2c2c2e',p:1190},
  {s:'codes',n:'Telegram Premium',id:'TGPremium',c:'code',i:'TG',bg:'#24A1DE',p:1590},
  {s:'codes',n:'PlayStation Store',id:'PSStore',c:'code',i:'PS',bg:'#00439c',p:990},
  {s:'codes',n:'Xbox Gift Cards',id:'Xbox',c:'code',i:'XB',bg:'#107c10',p:1390}
];

function setSec(s){
  sec=s;
  document.getElementById('sA').classList.toggle('active',s==='apps');
  document.getElementById('sC').classList.toggle('active',s==='codes');
  document.getElementById('bBox').style.display=s==='apps'?'block':'none';
  document.getElementById('tabs').style.display=s==='apps'?'flex':'none';
  document.getElementById('q').style.display=s==='apps'?'block':'none';
  render();
}
function setCat(c,b){
  cat=c;
  document.querySelectorAll('.tab').forEach(t=>t.classList.remove('active'));
  b.classList.add('active');
  render();
}
function togB(){
  bMode=!bMode; picked=[];
  document.getElementById('bBox').classList.toggle('on',bMode);
  document.getElementById('bHint').innerText=bMode?'● Выбери до 5 приложений ниже':'● Нажми, чтобы включить';
  updS(); render();
}
function updS(){
  for(let k=0;k<5;k++){
    const e=document.getElementById('sl'+k);
    e.innerText=picked[k]?picked[k].i:'+';
    e.style.background=picked[k]?picked[k].bg:'#2c2c2e';
    e.style.color=picked[k]?(picked[k].tc||'#fff'):'#8e8e93';
  }
  const bar=document.getElementById('bBar');
  bar.style.display=(bMode&&picked.length>0)?'block':'none';
  bar.innerText='Оформить набор ('+picked.length+'/5) за '+PRICES.bundle5+' ₽';
}
function tap(it){
  if(bMode&&sec==='apps'){
    const i=picked.indexOf(it);
    if(i>-1)picked.splice(i,1); else if(picked.length<5)picked.push(it);
    updS(); render(); return;
  }
  openC(it.id,[it],it.p||PRICES.oneApp);
}
function openB(){ openC('Nabor_'+picked.map(x=>x.id).join('_'),picked,PRICES.bundle5); }
function openC(code,items,pr){
  document.getElementById('cT').innerText=items.length>1?'Набор ('+items.length+')':items[0].n;
  const box=document.getElementById('cIt'); box.innerHTML='';
  items.forEach(x=>{const p=document.createElement('div');p.style.margin='4px 0';p.innerText='• '+x.n;box.append(p);});
  document.getElementById('cSum').innerText=pr+' ₽';
  document.getElementById('cBtn').innerText='Оплатить '+pr+' ₽ →';
  document.getElementById('cBtn').onclick=()=>go((code+'_'+pr+'rub').slice(0,60));
  document.getElementById('chk').style.display='block';
}
function render(){
  const q=document.getElementById('q').value.toLowerCase(),g=document.getElementById('grid');
  g.innerHTML='';
  if(sec==='codes'){
    g.style.display='block';
    DB.filter(x=>x.s==='codes').forEach(x=>{
      const card=document.createElement('div'); card.className='code-card'; card.onclick=()=>tap(x);
      const ic=document.createElement('div'); ic.className='code-ico'; ic.style.background=x.bg; ic.innerText=x.i;
      const info=document.createElement('div'); info.style.flex='1';
      info.innerHTML='<b style="font-size:15px">'+x.n+'</b><div style="font-size:12px;color:#8e8e93;margin-top:2px">от '+x.p+' ₽</div>';
      const arr=document.createElement('div'); arr.style.color='#8e8e93'; arr.innerText='›';
      card.append(ic,info,arr); g.append(card);
    });
    return;
  }
  g.style.display='grid';
  DB.filter(x=>x.s==='apps'&&(cat==='all'||x.c===cat)&&x.n.toLowerCase().includes(q)).forEach(x=>{
    const d=document.createElement('div'); d.className='g-item'; d.onclick=()=>tap(x);
    const ic=document.createElement('div'); ic.className='g-icon'; ic.style.background=x.bg; ic.style.color=x.tc||'#fff'; ic.innerText=x.i;
    if(bMode&&picked.indexOf(x)>-1){const ck=document.createElement('div');ck.className='g-chk';ck.innerText='✓';ic.append(ck);}
    const nm=document.createElement('div'); nm.className='g-name'; nm.innerText=x.n;
    d.append(ic,nm); g.append(d);
  });
}
function tab(p,e){
  document.querySelectorAll('.page').forEach(x=>x.classList.remove('active'));
  document.getElementById('p-'+p).classList.add('active');
  document.querySelectorAll('.nav-item').forEach(x=>x.classList.remove('active'));
  e.classList.add('active');
}
function go(c){
  const u='https://'+'t.me'+'/M95store_bot?start='+encodeURIComponent(c);
  if(tg&&tg.openTelegramLink){tg.openTelegramLink(u);tg.close();}
  else window.open(u,'_blank');
}
render();

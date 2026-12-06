const PRICES = { oneApp: 790, bundle5: 1990 };
const tg = window.Telegram && window.Telegram.WebApp ? window.Telegram.WebApp : null;
if(tg){ tg.expand(); tg.setHeaderColor('#0d0d0f'); tg.setBackgroundColor('#0d0d0f'); }
let sec='apps', cat='all', bMode=false, picked=[];

const SVG = {
  Sber:'<svg viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="9.5" stroke="#fff" stroke-width="2.4"/><path d="M8 12.2l2.8 2.8 6.5-6.5" stroke="#fff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  TBank:'<svg viewBox="0 0 24 24" fill="#111"><path d="M4 4h16v8c0 5.2-8 9-8 9s-8-3.8-8-9V4z"/><path d="M8.5 8h7v2.2h-2.3V16h-2.4v-5.8H8.5V8z" fill="#ffdd2d"/></svg>',
  Alfa:'<svg viewBox="0 0 24 24" fill="#fff"><path d="M12 3L6.5 18h2.8l1.1-3.2h3.2l1.1 3.2h2.8L12 3zm-.8 9.4L12 9.8l.8 2.6h-1.6zM6 19.5h12V22H6v-2.5z"/></svg>',
  VTB:'<svg viewBox="0 0 24 24" fill="#fff"><path d="M5 7h15l-.8 2.5H4.2L5 7zm-1.2 4h15l-.8 2.5H3l.8-2.5zm-1.2 4h15l-.8 2.5H1.8l.8-2.5z"/></svg>',
  VK:'<svg viewBox="0 0 24 24" fill="#fff"><path d="M13.1 18c-5.5 0-8.6-3.8-8.7-10h2.8c.1 4.6 2.1 6.5 3.7 6.9V8h2.6v3.9c1.6-.2 3.2-2 3.8-3.9h2.6c-.4 2.4-2.2 4.2-3.5 4.9 1.3.6 3.3 2.2 4 5.1h-2.9c-.6-1.9-2.1-3.4-4.1-3.6V18h-.3z"/></svg>',
  ChatGPT:'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.9"><circle cx="12" cy="12" r="4"/><path d="M12 3v5M12 16v5M4.2 7.5l4.3 2.5M15.5 14l4.3 2.5M19.8 7.5l-4.3 2.5M8.5 14l-4.3 2.5"/></svg>',
  TikTok:'<svg viewBox="0 0 24 24" fill="#fff"><path d="M16.5 3h-2.8v11.2a2.6 2.6 0 1 1-2.6-2.6c.3 0 .6 0 .8.1V8.8a5.4 5.4 0 1 0 4.6 5.4V8.5c1.1.8 2.4 1.3 3.8 1.3V7a4.2 4.2 0 0 1-3.8-4z"/></svg>',
  CapCut:'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.3" stroke-linecap="round"><path d="M4 7l16 10M20 7L4 17"/><rect x="3" y="6" width="18" height="12" rx="2"/></svg>',
  Avito:'<svg viewBox="0 0 24 24"><circle cx="8" cy="8.5" r="3.5" fill="#965eeb"/><circle cx="16.5" cy="7.5" r="2.3" fill="#00aaff"/><circle cx="7.5" cy="16.5" r="2.2" fill="#ff4053"/><circle cx="15.5" cy="15.5" r="4.3" fill="#04e061"/></svg>',
  Ozon:'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6"><circle cx="12" cy="12" r="6.5"/></svg>',
  YandexGo:'<svg viewBox="0 0 24 24" fill="#111"><path d="M13.5 4h2.7v16h-2.7v-6.5h-1.2L9.4 20H6.5l3.3-7.1C8 12.2 7 10.6 7 8.6 7 5.7 9.2 4 12.5 4h1zm0 2.3h-.9c-1.8 0-2.9.9-2.9 2.4 0 1.6 1 2.5 2.8 2.5h1V6.3z"/></svg>',
  WB:'<svg viewBox="0 0 24 24" fill="#fff"><path d="M3 7h2.4l1.5 6.8L8.6 7h2l1.7 6.8L13.8 7h2.3l-2.6 10h-2.1L9.6 10.5 7.8 17H5.7L3 7zm14 0h3.3c1.8 0 2.9.9 2.9 2.3 0 1-.6 1.7-1.5 2 1.1.3 1.8 1.1 1.8 2.2 0 1.6-1.2 2.5-3.2 2.5H17V7z"/></svg>',
  Apple:'<svg viewBox="0 0 24 24" fill="#fff"><path d="M16.4 12.6c0-2.1 1.7-3.2 1.8-3.3-1-1.4-2.5-1.6-3-1.7-1.3-.1-2.5.8-3.1.8-.7 0-1.7-.7-2.8-.7-1.4 0-2.8.8-3.5 2.1-1.5 2.6-.4 6.5 1.1 8.6.7 1 1.6 2.2 2.7 2.1 1.1 0 1.5-.7 2.8-.7 1.3 0 1.7.7 2.8.7 1.2 0 1.9-1 2.6-2.1.8-1.2 1.2-2.4 1.2-2.4-.1-.1-2.6-1-2.6-3.4zM14.3 6.2c.6-.7 1-1.7.9-2.7-.9 0-1.9.6-2.5 1.3-.5.6-1 1.6-.9 2.6 1 .1 1.9-.5 2.5-1.2z"/></svg>',
  TG:'<svg viewBox="0 0 24 24" fill="#fff"><path d="M20.5 4.5L3.3 11.1c-1.2.5-1.2 1.1-.2 1.4l4.4 1.4 10.2-6.4c.5-.3.9-.1.6.2l-8.3 7.5-.3 4.5c.4 0 .6-.2.9-.4l2.1-2 4.4 3.2c.8.4 1.4.2 1.6-.8l2.9-13.6c.3-1.2-.5-1.7-1.3-1.6z"/></svg>',
  PS:'<svg viewBox="0 0 24 24" fill="#fff"><path d="M9.5 4v14.8l3.2 1V8.2c0-.6.3-1 .8-.8.6.2.7.7.7 1.3v4.6c2.2 1.1 3.9 0 3.9-2.9 0-3-1.1-4.3-4.2-5.4-1.2-.4-3-.9-4.4-1zm-5.8 11.5c-1.7.7-2 1.9-.5 2.5 1.5.6 3.7.7 5.5.2v-1.6l-2.3.7c-.8.2-1.6.1-1.9-.2-.3-.3 0-.7.8-1l3.4-1.2v-1.7l-5 2.3zm16.6-.4c-1.5-.5-3.4-.6-5.1-.2v1.6l2.5-.7c.8-.2 1.6-.1 1.9.2.3.3 0 .7-.8 1l-3.6 1.3v1.7l5.3-2c1.7-.7 1.9-2 .3-2.9z"/></svg>',
  Xbox:'<svg viewBox="0 0 24 24" fill="#fff"><circle cx="12" cy="12" r="9" fill="none" stroke="#fff" stroke-width="2"/><path d="M7.5 6.5c2.2 1.5 6.8 6.2 9 11M16.5 6.5c-2.2 1.5-6.8 6.2-9 11" stroke="#fff" stroke-width="2.1" stroke-linecap="round"/></svg>'
};

const DB=[
  {s:'apps',n:'Сбербанк',id:'Sber',c:'bank',i:'С',svg:'Sber',bg:'linear-gradient(135deg,#21a038,#00d959)'},
  {s:'apps',n:'Т-Банк',id:'TBank',c:'bank',i:'Т',svg:'TBank',bg:'linear-gradient(135deg,#ffdd2d,#ffb800)',tc:'#000'},
  {s:'apps',n:'Альфа-Банк',id:'Alfa',c:'bank',i:'А',svg:'Alfa',bg:'linear-gradient(135deg,#ef3124,#b81409)'},
  {s:'apps',n:'ВТБ Банк',id:'VTB',c:'bank',i:'ВТБ',svg:'VTB',bg:'linear-gradient(135deg,#002882,#0062ff)'},
  {s:'apps',n:'ChatGPT',id:'ChatGPT',c:'ai',i:'AI',svg:'ChatGPT',bg:'linear-gradient(135deg,#10a37f,#066e54)'},
  {s:'apps',n:'ВКонтакте',id:'VK',c:'msg',i:'VK',svg:'VK',bg:'linear-gradient(135deg,#0077ff,#0051cc)'},
  {s:'apps',n:'TikTok',id:'TikTok',c:'msg',i:'TT',svg:'TikTok',bg:'linear-gradient(135deg,#252529,#09090b)'},
  {s:'apps',n:'CapCut',id:'CapCut',c:'ai',i:'CC',svg:'CapCut',bg:'linear-gradient(135deg,#2c2c30,#121214)'},
  {s:'apps',n:'Авито',id:'Avito',c:'srv',i:'АВ',svg:'Avito',bg:'#ffffff',tc:'#000'},
  {s:'apps',n:'Озон Банк',id:'Ozon',c:'bank',i:'OZ',svg:'Ozon',bg:'linear-gradient(135deg,#005bff,#003bb3)'},
  {s:'apps',n:'Яндекс Go',id:'YandexGo',c:'srv',i:'Go',svg:'YandexGo',bg:'linear-gradient(135deg,#ffcc00,#ff9900)',tc:'#000'},
  {s:'apps',n:'Wildberries',id:'WB',c:'srv',i:'WB',svg:'WB',bg:'linear-gradient(135deg,#cb11ab,#7b0967)'},
  {s:'apps',n:'Макс',id:'Max',c:'msg',i:'M',bg:'linear-gradient(135deg,#ff2d55,#b80028)'},
  {s:'apps',n:'Газпромбанк',id:'GPB',c:'bank',i:'ГПБ',bg:'linear-gradient(135deg,#1c3f95,#0d2259)'},
  {s:'apps',n:'2ГИС',id:'2GIS',c:'srv',i:'2ГИС',bg:'linear-gradient(135deg,#19b000,#0f6e00)'},
  {s:'apps',n:'Россельхоз',id:'RSHB',c:'bank',i:'РСХБ',bg:'linear-gradient(135deg,#2e7d32,#174719)'},
  {s:'codes',n:'Apple Gift Cards',id:'Apple1000',c:'code',i:'',svg:'Apple',bg:'#2c2c2e',p:1190},
  {s:'codes',n:'Telegram Premium',id:'TGPremium',c:'code',i:'TG',svg:'TG',bg:'#24A1DE',p:1590},
  {s:'codes',n:'PlayStation Store',id:'PSStore',c:'code',i:'PS',svg:'PS',bg:'#00439c',p:990},
  {s:'codes',n:'Xbox Gift Cards',id:'Xbox',c:'code',i:'XB',svg:'Xbox',bg:'#107c10',p:1390}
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
      const ic=document.createElement('div'); ic.className='code-ico'; ic.style.background=x.bg;
      if(x.svg&&SVG[x.svg]) ic.innerHTML=SVG[x.svg]; else ic.innerText=x.i;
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
    const ic=document.createElement('div'); ic.className='g-icon'; ic.style.background=x.bg; ic.style.color=x.tc||'#fff';
    if(x.svg&&SVG[x.svg]) ic.innerHTML=SVG[x.svg]; else ic.innerText=x.i;
    if(bMode&&picked.indexOf(x)>-1){const ck=document.createElement('div');ck.className='g-chk';ck.innerText='✓';ic.append(ck);}
    const nm=document.createElement('div'); nm.className='g-name'; nm.innerText=x.n;
    d.append(ic,nm); g.append(d);
  });
}
function tab(p,e){
  document.querySelectorAll('.page').forEach(x=>x.classList.remove('active'));
  document.getElementById('p-'+p).classList.add('active');
  document.querySelectorAll('.nav-item').forEach(x=>x.classList.remove('active'));

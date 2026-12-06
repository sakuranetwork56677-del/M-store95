const PRICES = { oneApp: 790, bundle5: 1990 };
const tg = window.Telegram && window.Telegram.WebApp ? window.Telegram.WebApp : null;
if(tg){ tg.expand(); tg.setHeaderColor('#0d0d0f'); tg.setBackgroundColor('#0d0d0f'); }
let sec='apps', cat='all', bMode=false, picked=[];
const DB=[
  {s:'apps',n:'Макс',id:'Max',c:'msg',i:'M',bg:'#ff2d55'},
  {s:'apps',n:'ВКонтакте',id:'VK',c:'msg',i:'VK',bg:'#0077ff'},
  {s:'apps',n:'Сбербанк',id:'Sber',c:'bank',i:'С',bg:'#21a038'},
  {s:'apps',n:'Авито',id:'Avito',c:'srv',i:'АВ',bg:'#00aaff'},
  {s:'apps',n:'ВТБ Банк',id:'VTB',c:'bank',i:'ВТБ',bg:'#002882'},
  {s:'apps',n:'Т-Банк',id:'TBank',c:'bank',i:'Т',bg:'#ffdd2d',tc:'#000'},
  {s:'apps',n:'Альфа-Банк',id:'Alfa',c:'bank',i:'А',bg:'#ef3124'},
  {s:'apps',n:'ChatGPT',id:'ChatGPT',c:'ai',i:'AI',bg:'#10a37f'},
  {s:'apps',n:'Газпромбанк',id:'GPB',c:'bank',i:'ГПБ',bg:'#1c3f95'},
  {s:'apps',n:'Озон Банк',id:'Ozon',c:'bank',i:'OZ',bg:'#005bff'},
  {s:'apps',n:'Яндекс Go',id:'YandexGo',c:'srv',i:'Go',bg:'#ffcc00',tc:'#000'},
  {s:'apps',n:'2ГИС',id:'2GIS',c:'srv',i:'2ГИС',bg:'#19b000'},
  {s:'apps',n:'TikTok',id:'TikTok',c:'msg',i:'TT',bg:'#1c1c1e'},
  {s:'apps',n:'CapCut',id:'CapCut',c:'ai',i:'CC',bg:'#2c2c2e'},
  {s:'apps',n:'Wildberries',id:'WB',c:'srv',i:'WB',bg:'#cb11ab'},
  {s:'apps',n:'Россельхоз',id:'RSHB',c:'bank',i:'РСХБ',bg:'#2e7d32'},
  {s:'codes',n:'Apple 1000₽',id:'Apple1000',c:'code',i:'',bg:'#2c2c2e',p:1190},
  {s:'codes',n:'TG Premium',id:'TGPremium',c:'code',i:'TG',bg:'#24A1DE',p:1590},
  {s:'codes',n:'PS Store',id:'PSStore',c:'code',i:'PS',bg:'#00439c',p:990},
  {s:'codes',n:'Steam 500₽',id:'Steam500',c:'code',i:'STM',bg:'#171a21',p:650}
];
function setSec(s){sec=s;document.getElementById('sA').classList.toggle('active',s==='apps');document.getElementById('sC').classList.toggle('active',s==='codes');document.getElementById('bBox').style.display=s==='apps'?'block':'none';document.getElementById('tabs').style.display=s==='apps'?'flex':'none';render();}
function setCat(c,b){cat=c;document.querySelectorAll('.tab').forEach(t=>t.classList.remove('active'));b.classList.add('active');render();}
function togB(){bMode=!bMode;picked=[];document.getElementById('bBox').classList.toggle('on',bMode);document.getElementById('bHint').innerText=bMode?'● Выбери до 5 приложений ниже':'● Нажми, чтобы включить';updS();render();}
function updS(){for(let k=0;k<5;k++){const e=document.getElementById('sl'+k);e.innerText=picked[k]?picked[k].i:'+';e.style.background=picked[k]?picked[k].bg:'#2c2c2e';e.style.color=picked[k]?(picked[k].tc||'#fff'):'#8e8e93';}const bar=document.getElementById('bBar');bar.style.display=(bMode&&picked.length>0)?'block':'none';bar.innerText='Оформить набор ('+picked.length+'/5) за '+PRICES.bundle5+' ₽';}
function tap(it){if(bMode&&sec==='apps'){const i=picked.indexOf(it);if(i>-1)picked.splice(i,1);else if(picked.length<5)picked.push(it);updS();render();return;}openC(it.id,[it],it.p||PRICES.oneApp);}
function openB(){openC('Nabor_'+picked.map(x=>x.id).join('_'),picked,PRICES.bundle5);}
function openC(code,items,pr){document.getElementById('cT').innerText=items.length>1?'Набор ('+items.length+')':items[0].n;const box=document.getElementById('cIt');box.innerHTML='';items.forEach(x=>{const p=document.createElement('div');p.style.margin='4px 0';p.innerText='• '+x.n;box.append(p);});document.getElementById('cSum').innerText=pr+' ₽';document.getElementById('cBtn').innerText='Оплатить '+pr+' ₽ →';document.getElementById('cBtn').onclick=()=>go((code+'_'+pr+'rub').slice(0,60));document.getElementById('chk').style.display='block';}
function render(){const q=document.getElementById('q').value.toLowerCase(),g=document.getElementById('grid');g.innerHTML='';DB.filter(x=>x.s===sec&&(sec!=='apps'||cat==='all'||x.c===cat)&&x.n.toLowerCase().includes(q)).forEach(x=>{const d=document.createElement('div');d.className='g-item';d.onclick=()=>tap(x);const ic=document.createElement('div');ic.className='g-icon';ic.style.background=x.bg;ic.style.color=x.tc||'#fff';ic.innerText=x.i;if(bMode&&picked.indexOf(x)>-1){const ck=document.createElement('div');ck.className='g-chk';ck.innerText='✓';ic.append(ck);}const nm=document.createElement('div');nm.className='g-name';nm.innerText=x.n;d.append(ic,nm);g.append(d);});}
function tab(p,e){document.querySelectorAll('.page').forEach(x=>x.classList.remove('active'));document.getElementById('p-'+p).classList.add('active');document.querySelectorAll('.nav-item').forEach(x=>x.classList.remove('active'));e.classList.add('active');}
function go(c){const u='https://'+'t.me'+'/M95store_bot?start='+encodeURIComponent(c);if(tg&&tg.openTelegramLink){tg.openTelegramLink(u);tg.close();}else window.open(u,'_blank');}
render();

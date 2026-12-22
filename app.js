const PRICES = { oneApp: 490, bundle5: 1499 };
const tg = window.Telegram && window.Telegram.WebApp ? window.Telegram.WebApp : null;
if(tg){ tg.expand(); tg.setHeaderColor('#0d0d0f'); tg.setBackgroundColor('#0d0d0f'); }
document.getElementById('bPriceLbl').innerText = PRICES.bundle5 + ' ₽';
let sec='apps', cat='all', bMode=false, picked=[];

const DB=[
  {s:'apps',n:'Сбербанк',id:'Sber',c:'bank',catName:'Банки',i:'С',img:'images (5).jpeg',bg:'#21a038',pop:1},
  {s:'apps',n:'Т-Банк',id:'TBank',c:'bank',catName:'Банки',i:'Т',img:'2238e3ca-e3e7-41d0-b037-777ddc637a5b.png',bg:'#ffdd2d',tc:'#000',pop:1},
  {s:'apps',n:'Альфа-Банк',id:'Alfa',c:'bank',catName:'Банки',i:'А',img:'images.png',bg:'#ef3124',pop:1},
  {s:'apps',n:'ВТБ Банк',id:'VTB',c:'bank',catName:'Банки',i:'ВТБ',img:'vtbr--600.png',bg:'#002882',pop:1},
  {s:'apps',n:'ChatGPT',id:'ChatGPT',c:'ai',catName:'Нейросети',i:'AI',img:'images (3).png',bg:'#10a37f',pop:1},
  {s:'apps',n:'ВКонтакте',id:'VK',c:'msg',catName:'Общение',i:'VK',img:'5968835.png',bg:'#0077ff',pop:1},
  {s:'apps',n:'Авито',id:'Avito',c:'srv',catName:'Сервисы',i:'АВ',img:'images (2).png',bg:'#00aaff',pop:1},
  {s:'apps',n:'TikTok',id:'TikTok',c:'msg',catName:'Развлечения',i:'TT',img:'tiktok-official-colorful-music-note-vector-logo_593183-652.jpg',bg:'#111',pop:1},
  {s:'apps',n:'CapCut',id:'CapCut',c:'ai',catName:'Нейросети',i:'CC',img:'images (1).png',bg:'#111'},
  {s:'apps',n:'Озон Банк',id:'Ozon',c:'bank',catName:'Банки',i:'OZ',img:'app.png',bg:'#005bff'},
  {s:'apps',n:'Яндекс Go',id:'YandexGo',c:'srv',catName:'Сервисы',i:'Go',img:'images (4).jpeg',bg:'#ffcc00',tc:'#000'},
  {s:'apps',n:'Wildberries',id:'WB',c:'srv',catName:'Сервисы',i:'WB',img:'images (3).jpeg',bg:'#cb11ab'},
  {s:'apps',n:'Макс',id:'Max',c:'msg',catName:'Общение',i:'M',img:'unnamed.webp',bg:'#34c759'},
  {s:'apps',n:'Газпромбанк',id:'GPB',c:'bank',catName:'Банки',i:'ГПБ',img:'0660e89e-0417-44fb-bb9b-ba42357a0a2b.png',bg:'#1c3f95'},
  {s:'apps',n:'2ГИС',id:'2GIS',c:'srv',catName:'Сервисы',i:'2ГИС',bg:'#19b000'},
  {s:'apps',n:'Россельхоз',id:'RSHB',c:'bank',catName:'Банки',i:'РСХБ',img:'unnamed.png',bg:'#2e7d32'},
  {s:'codes',n:'Apple Gift Cards',id:'Apple1000',c:'code',catName:'Подарочные карты',i:'',bg:'#1c1c1e',p:1190},
  {s:'codes',n:'Telegram Premium',id:'TGPremium',c:'code',catName:'Подписки',i:'TG',bg:'#24A1DE',p:1590},
  {s:'codes',n:'PlayStation Store',id:'PSStore',c:'code',catName:'Игры',i:'PS',bg:'#00439c',p:990},
  {s:'codes',n:'Xbox Gift Cards',id:'Xbox',c:'code',catName:'Игры',i:'XB',bg:'#107c10',p:1390}
];

function setSec(s){
  sec=s;
  document.getElementById('sA').classList.toggle('active',s==='apps');
  document.getElementById('sC').classList.toggle('active',s==='codes');
  document.getElementById('bBox').style.display=s==='apps'?'block':'none';
  document.getElementById('q').style.display=s==='apps'?'block':'none';
  if(document.getElementById('appsWrap')) document.getElementById('appsWrap').style.display=s==='apps'?'block':'none';
  if(document.getElementById('tabs')) document.getElementById('tabs').style.display=s==='apps'?'flex':'none';
  render();
}
function setCat(c,b){
  cat=c;
  document.querySelectorAll('.cat-tile,.tab').forEach(t=>t.classList.remove('active'));
  b.classList.add('active');
  render();
}
function togB(){
  bMode=!bMode; picked=[];
  document.getElementById('bBox').classList.toggle('on',bMode);
  document.getElementById('bHint').innerText=bMode?'● Выберите до 5 приложений ниже':'● Нажмите, чтобы собрать свой набор';
  updS(); render();
}
function updS(){
  for(let k=0;k<5;k++){
    const e=document.getElementById('sl'+k);
    if(picked[k]){
      e.innerHTML=picked[k].img?'<img src="'+encodeURI(picked[k].img)+'" style="width:100%;height:100%;object-fit:cover;border-radius:10px">':picked[k].i;
      e.style.background=picked[k].bg; e.style.color=picked[k].tc||'#fff'; e.style.border='none';
    } else {
      e.innerText='+'; e.style.background=''; e.style.color='#8e8e93';
    }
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
  items.forEach(x=>{const p=document.createElement('div');p.style.margin='5px 0';p.innerText='• '+x.n;box.append(p);});
  document.getElementById('cSum').innerText=pr+' ₽';
  document.getElementById('cBtn').innerText='Оплатить '+pr+' ₽ →';
  document.getElementById('cBtn').onclick=()=>go((code+'_'+pr+'rub').slice(0,60));
  document.getElementById('chk').style.display='block';
}
function makeIcon(x,cls){
  const ic=document.createElement('div'); ic.className=cls; ic.style.background=x.bg; ic.style.color=x.tc||'#fff'; ic.style.overflow='hidden';
  if(x.img){ const im=document.createElement('img'); im.src=encodeURI(x.img); im.style.width='100%'; im.style.height='100%'; im.style.objectFit='cover'; ic.append(im); } else ic.innerText=x.i;
  if(bMode&&picked.indexOf(x)>-1){ const ck=document.createElement('div'); ck.className='g-chk'; ck.innerText='✓'; ic.append(ck); }
  return ic;
}
function render(){
  const q=document.getElementById('q').value.toLowerCase();
  const pop=document.getElementById('popGrid'), lst=document.getElementById('listGrid'), grd=document.getElementById('grid');
  if(pop && lst){
    pop.innerHTML=''; lst.innerHTML='';
    if(sec==='codes'){
      DB.filter(x=>x.s==='codes').forEach(x=>{
        const r=document.createElement('div'); r.className='list-row'; r.onclick=()=>tap(x);
        r.append(makeIcon(x,'list-ico'));
        const inf=document.createElement('div'); inf.style.flex='1';
        inf.innerHTML='<b style="font-size:16px">'+x.n+'</b><div style="font-size:13px;color:#8e8e93;margin-top:2px">от '+x.p+' ₽</div>';
        const arr=document.createElement('div'); arr.style.color='#c7c7cc'; arr.style.fontSize='20px'; arr.innerText='›';
        r.append(inf,arr); lst.append(r);
      });
      return;
    }
    DB.filter(x=>x.s==='apps'&&x.pop).forEach(x=>{
      const d=document.createElement('div'); d.className='g-item'; d.onclick=()=>tap(x);
      const nm=document.createElement('div'); nm.className='g-name'; nm.innerText=x.n;
      d.append(makeIcon(x,'g-icon'),nm); pop.append(d);
    });
    DB.filter(x=>x.s==='apps'&&(cat==='all'||x.c===cat)&&x.n.toLowerCase().includes(q)).forEach(x=>{
      const r=document.createElement('div'); r.className='list-row'; r.onclick=()=>tap(x);
      r.append(makeIcon(x,'list-ico'));
      const inf=document.createElement('div'); inf.style.flex='1';
      inf.innerHTML='<b style="font-size:16px">'+x.n+'</b><div style="font-size:13px;color:#8e8e93;margin-top:2px">'+x.catName+'</div>';
      const pr=document.createElement('div'); pr.style.fontWeight='700'; pr.style.color='#0055ff'; pr.innerText=PRICES.oneApp+' ₽';
      r.append(inf,pr); lst.append(r);
    });
    return;
  }
  if(grd){
    grd.innerHTML='';
    if(sec==='codes'){
      grd.style.display='block';
      DB.filter(x=>x.s==='codes').forEach(x=>{
        const card=document.createElement('div'); card.className='code-card'; card.onclick=()=>tap(x);
        card.append(makeIcon(x,'code-ico'));
        const info=document.createElement('div'); info.style.flex='1';
        info.innerHTML='<b style="font-size:15px">'+x.n+'</b><div style="font-size:12px;color:#8e8e93;margin-top:2px">от '+x.p+' ₽</div>';
        const arr=document.createElement('div'); arr.style.color='#8e8e93'; arr.innerText='›';
        card.append(info,arr); grd.append(card);
      });
      return;
    }
    grd.style.display='grid';
    DB.filter(x=>x.s==='apps'&&(cat==='all'||x.c===cat)&&x.n.toLowerCase().includes(q)).forEach(x=>{
      const d=document.createElement('div'); d.className='g-item'; d.onclick=()=>tap(x);
      const nm=document.createElement('div'); nm.className='g-name'; nm.innerText=x.n;
      d.append(makeIcon(x,'g-icon'),nm); grd.append(d);
    });
  }
}
function tab(p,e){
  document.querySelectorAll('.page').forEach(x=>x.classList.remove('active'));
  document.getElementById('p-'+p).classList.add('active');
  document.querySelectorAll('.nav-item').forEach(x=>x.classList.remove('active'));
  e.classList.add('active');
}
function go(c){
  const u = c === 'Support'
    ? 'https://' + 't.me' + '/FHM095'
    : 'https://' + 't.me' + '/M95store_bot?start=' + encodeURIComponent(c);
  if(tg && tg.openTelegramLink){ tg.openTelegramLink(u); tg.close(); }
  else window.open(u, '_blank');
}
render();
(function addDocsBlock(){
  const old = document.getElementById('m95-docs-block');
  if (old) old.remove();
  const items = [
    ['Публичная оферта', 'offer'],
    ['Безопасность платежей и передача данных', 'payments'],
    ['Политика конфиденциальности', 'privacy'],
    ['Согласие на получение рекламы', 'ads-consent'],
    ['Согласие на обработку ПДн для рекламы', 'pd-ads'],
    ['Контакты и реквизиты', 'contacts']
  ];
  const pages = Array.from(document.querySelectorAll('.page'));
  const target = document.getElementById('p-profile')
    || pages.find(el => /поддержк|профиль/i.test(el.textContent || ''))
    || pages[pages.length - 1];
  if (!target) return;

  const wrap = document.createElement('div');
  wrap.id = 'm95-docs-block';
  wrap.style.marginTop = '16px';

  const title = document.createElement('div');
  title.innerText = 'Документы';
  title.style.cssText = 'font-size:13px;color:#8e8e93;margin:0 0 8px 4px';

  const box = document.createElement('div');
  box.style.cssText = 'background:#17171d;border:1px solid #262630;border-radius:14px;overflow:hidden';

  items.forEach(([label, hash], idx) => {
    const a = document.createElement('a');
    const fullUrl = new URL('docs.html#' + hash, window.location.href).href;
    a.href = fullUrl;
    a.target = '_blank';
    a.rel = 'noopener';
    a.onclick = (e) => {
      if (tg && tg.openLink) {
        e.preventDefault();
        tg.openLink(fullUrl);
      }
    };
    a.style.cssText = 'display:flex;justify-content:space-between;align-items:center;padding:13px 14px;color:#f5f5f7;text-decoration:none;font-size:14px;'
      + (idx < items.length - 1 ? 'border-bottom:1px solid #262630;' : '');
    a.innerHTML = '<span>' + label + '</span><span style="color:#8e8e93">›</span>';
    box.appendChild(a);
  });

  wrap.appendChild(title);
  wrap.appendChild(box);
  target.appendChild(wrap);
})();

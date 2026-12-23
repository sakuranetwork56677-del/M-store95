<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>iMint — Каталог приложений</title>
<script src="https://telegram.org"></script>
<style>
  *{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
  body{font-family:-apple-system,BlinkMacSystemFont,'SF Pro Text',sans-serif;background:#0d0d0f;color:#f5f5f7;padding:14px 14px 86px}
  .page{display:none}.page.active{display:block}
  .hdr{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
  .brand{font-size:22px;font-weight:800;letter-spacing:-.3px}
  .seg{display:flex;background:#17171d;border:1px solid #262630;border-radius:12px;padding:3px;margin-bottom:12px}
  .seg button{flex:1;border:none;background:none;color:#8e8e93;padding:9px;border-radius:9px;font-size:14px;font-weight:600}
  .seg button.active{background:#262630;color:#fff}
  .bundle{background:linear-gradient(135deg,#18243d,#17171d);border:1px solid #2b3f66;border-radius:16px;padding:13px;margin-bottom:12px;cursor:pointer}
  .bundle.on{border-color:#4f8cff}
  .b-top{display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:15px}
  .b-hint{font-size:12px;color:#9cb3e0;margin:4px 0 10px}
  .slots{display:grid;grid-template-columns:repeat(5,1fr);gap:8px}
  .slot{aspect-ratio:1;border-radius:11px;border:1px dashed #42557a;display:flex;align-items:center;justify-content:center;color:#8e8e93;font-size:18px;font-weight:700;overflow:hidden}
  #bBar{display:none;width:100%;margin-top:10px;border:none;border-radius:11px;background:#0066ff;color:#fff;padding:11px;font-size:14px;font-weight:700}
  #q{width:100%;background:#17171d;border:1px solid #262630;border-radius:12px;padding:11px 13px;color:#fff;font-size:14px;margin-bottom:10px;outline:none}
  .tabs{display:flex;gap:7px;overflow-x:auto;padding-bottom:6px;margin-bottom:10px}
  .tab{flex:0 0 auto;background:#17171d;border:1px solid #262630;color:#b8b8c2;border-radius:10px;padding:7px 12px;font-size:13px;font-weight:600}
  .tab.active{background:#fff;color:#0d0d0f;border-color:#fff}
  #grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px 8px}
  .g-item{display:flex;flex-direction:column;align-items:center;text-align:center;cursor:pointer}
  .g-icon{position:relative;width:62px;height:62px;border-radius:15px;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:18px;margin-bottom:6px}
  .g-chk{position:absolute;top:4px;right:4px;width:20px;height:20px;border-radius:50%;background:#0066ff;color:#fff;font-size:12px;display:flex;align-items:center;justify-content:center}
  .g-name{font-size:12px;color:#e5e5ea;line-height:1.2}
  .code-card{display:flex;align-items:center;gap:12px;background:#17171d;border:1px solid #262630;border-radius:14px;padding:12px;margin-bottom:10px;cursor:pointer}
  .code-ico{width:46px;height:46px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:800;flex:0 0 auto}
  .card{background:#17171d;border:1px solid #262630;border-radius:14px;padding:14px;margin-bottom:12px}
  .btn{width:100%;border:none;border-radius:12px;background:#0066ff;color:#fff;padding:13px;font-size:15px;font-weight:700;cursor:pointer}
  .nav{position:fixed;left:0;right:0;bottom:0;background:#121217;border-top:1px solid #262630;display:flex;padding:8px 6px 12px}
  .nav-item{flex:1;text-align:center;color:#8e8e93;font-size:11px;font-weight:600;cursor:pointer}
  .nav-item.active{color:#fff}
  .nav-item b{display:block;font-size:18px;margin-bottom:2px}
  #chk{display:none;position:fixed;inset:0;background:rgba(0,0,0,.68);z-index:20;padding:18px}
  .sheet{position:absolute;left:12px;right:12px;bottom:16px;background:#17171d;border:1px solid #2d2d38;border-radius:18px;padding:16px}
</style>
</head>
<body>
  <div id="p-catalog" class="page active">
    <div class="hdr">
      <div class="brand">iMint</div>
      <div style="font-size:12px;color:#8e8e93">iPhone / iPad</div>
    </div>

    <div class="seg">
      <button id="sA" class="active" onclick="setSec('apps')">Приложения</button>
      <button id="sC" onclick="setSec('codes')">Коды и подписки</button>
    </div>

    <div id="bBox" class="bundle" onclick="togB()">
      <div class="b-top">
        <span>Набор до 5 приложений</span>
        <span id="bPriceLbl">1499 ₽</span>
      </div>
      <div id="bHint" class="b-hint">● Нажмите, чтобы собрать свой набор</div>
      <div class="slots">
        <div id="sl0" class="slot">+</div>
        <div id="sl1" class="slot">+</div>
        <div id="sl2" class="slot">+</div>
        <div id="sl3" class="slot">+</div>
        <div id="sl4" class="slot">+</div>
      </div>
      <button id="bBar" onclick="event.stopPropagation();openB()">Оформить набор</button>
    </div>

    <input id="q" type="search" placeholder="Поиск приложения..." oninput="render()">

    <div id="tabs" class="tabs">
      <button class="tab active" onclick="setCat('all',this)">Все</button>
      <button class="tab" onclick="setCat('bank',this)">Банки</button>
      <button class="tab" onclick="setCat('ai',this)">Нейросети</button>
      <button class="tab" onclick="setCat('msg',this)">Общение</button>
      <button class="tab" onclick="setCat('srv',this)">Сервисы</button>
    </div>

    <div id="grid"></div>
  </div>

  <div id="p-profile" class="page">
    <div class="hdr"><div class="brand">Профиль</div></div>
    <div class="card">
      <div style="font-size:16px;font-weight:700;margin-bottom:4px">Поддержка iMint</div>
      <div style="font-size:13px;color:#8e8e93;margin-bottom:12px">Поможем с выбором, оплатой и установкой приложений</div>
      <button class="btn" onclick="go('Support')">Написать в поддержку</button>
    </div>
  </div>

  <div class="nav">
    <div class="nav-item active" onclick="tab('catalog',this)"><b>🛍</b>Каталог</div>
    <div class="nav-item" onclick="tab('profile',this)"><b>👤</b>Профиль</div>
  </div>

  <div id="chk" onclick="if(event.target===this)this.style.display='none'">
    <div class="sheet">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px">
        <b id="cT" style="font-size:17px">Заказ</b>
        <button onclick="document.getElementById('chk').style.display='none'" style="background:none;border:none;color:#8e8e93;font-size:20px">✕</button>
      </div>
      <div id="cIt" style="font-size:14px;color:#e5e5ea;margin-bottom:12px"></div>
      <div style="display:flex;justify-content:space-between;margin-bottom:12px;font-size:15px">
        <span style="color:#8e8e93">Итого</span>
        <b id="cSum">490 ₽</b>
      </div>
      <button id="cBtn" class="btn">Оплатить →</button>
    </div>
  </div>

  <script src="app.js"></script>
</body>
</html>

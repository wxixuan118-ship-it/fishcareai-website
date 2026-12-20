/*
 * App promo card, sticky bar, store dialog and shopping boxes for the pages listed
 * in site-compliance.js init() (body[data-fc-context]). On those pages app-cta.js
 * skips its own app boxes. Event names and params match app-cta.js and shop-links.js,
 * so GA4 reports stay continuous; keep SNOOZE_KEY in step with APP_BANNER_KEY in
 * site-compliance.js.
 */
(()=>{
'use strict';
const id=document.currentScript.dataset.context;
if(document.querySelector('#care-promo,.fg-hero'))return;
const UA=navigator.userAgent;
const PLATFORM=/iPhone|iPod|iPad/.test(UA)||(/Macintosh/.test(UA)&&navigator.maxTouchPoints>1)?'ios':/Android/.test(UA)?'android':/Mobi|Tablet/.test(UA)?'other':'desktop';
const [CATEGORY,PAGE_TYPE,SOURCE]={
 guides:['guides','guides_hub','freshwater'],betta:['guides','guide','freshwater'],
 compatibility:['compat','compat_hub','freshwater'],pair:['compat','compat_pair','freshwater'],
 tools:['tools','tools_hub','freshwater'],water:['tools','tool_water_parameter_checker','freshwater'],
 health:['health','health_hub','health'],spots:['health','health_symptom','health'],
 field:['tools','fish_identifier','identify']
}[id];
function emit(name,params){try{if(typeof window.gtag==='function')window.gtag('event',name,{page_path:location.pathname,...params})}catch{}}
// Legacy app_cta_* plus the Analytics 2.0 name, as in app-cta.js track().
function trackApp(event,placement,destination,text){
 const p={placement,button_location:placement,variant:'care-v2',page_category:CATEGORY,page_type:PAGE_TYPE,destination,
  campaign:'website_app_promotion',view_type:'visible_50',device:PLATFORM,source:SOURCE,cta_text:text||''};
 if(event!=='view')p.transport_type='beacon';
 emit('app_cta_'+event,p);emit('app_promo_'+event,p);
 if(event==='click')trackStore(destination,p);
}
function trackStore(destination,p){
 if(destination==='app_store')emit('app_store_click',p);
 if(destination==='google_play')emit('google_play_click',p);
}
function storeUrl(store,placement){
 return store==='ios'?'https://apps.apple.com/app/fishcare-ai/id6793299571?pt=128992060&ct='+SOURCE+'&mt=8'
  :'https://play.google.com/store/apps/details?id=com.fishcareai.app&referrer='+encodeURIComponent('utm_source=website&utm_medium=web&utm_campaign='+SOURCE+'&utm_content='+placement);
}
const MOBILE=PLATFORM==='ios'||PLATFORM==='android';
const STORE_NAME=PLATFORM==='ios'?'app_store':'google_play';
const QRS='<div class="app-qrs"><figure><img src="/assets/app-qr-app-store.svg" alt="QR code to download FishCare AI on the App Store" width="132" height="132">App Store</figure><figure><img src="/assets/app-qr-google-play.svg" alt="QR code to get FishCare AI on Google Play" width="132" height="132">Google Play</figure></div>';
// The store dialog. Opening it is the app click; a store link inside it only adds the
// store event, so one visit to the store is never counted as two app clicks.
function setupDialog(modal){
 modal.setAttribute('aria-label','Get FishCare AI');
 modal.addEventListener('click',e=>{if(e.target===modal)modal.close()});
 modal.querySelectorAll('[data-store]').forEach(a=>{
  a.href=storeUrl(a.dataset.store,id+'-dialog');a.target='_blank';a.rel='noopener';
  const destination=a.dataset.store==='ios'?'app_store':'google_play';
  a.addEventListener('click',()=>trackStore(destination,{placement:id+'-dialog',button_location:id+'-dialog',variant:'care-v2',page_category:CATEGORY,page_type:PAGE_TYPE,destination,campaign:'website_app_promotion',device:PLATFORM,source:SOURCE,cta_text:a.textContent.replace(/\s*↗$/,''),transport_type:'beacon'}));
 });
}
// A store button: the store on phones, the dialog elsewhere (the href is the fallback).
function setupLaunch(a,slot,modal){
 const placement=id+'-'+slot,text=a.textContent.replace(/\s*↗$/,'');
 a.href=MOBILE?storeUrl(PLATFORM,placement):'/app/';
 if(MOBILE){a.target='_blank';a.rel='noopener'}
 a.addEventListener('click',e=>{
  const dialog=!MOBILE&&typeof modal.showModal==='function';
  trackApp('click',placement,MOBILE?STORE_NAME:dialog?'store_dialog':'app_page',text);
  if(dialog){e.preventDefault();modal.showModal()}
 });
 return ()=>trackApp('view',placement,MOBILE?STORE_NAME:'store_dialog',text);
}
function onView(el,fn){
 if(!('IntersectionObserver' in window))return;
 const o=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){o.disconnect();fn()}},{threshold:.5});
 o.observe(el);
}
// Sticky bar: one bottom prompt at a time, and a dismissal lasts 7 days on the whole
// site, shared with the floating bar in site-compliance.js. iPhone Safari already shows
// Apple's own banner on pages with the meta tag.
const SNOOZE_KEY='fishcare-app-banner-v2';
function setupBar(bar,shown,modal,view){
 let dismissed=PLATFORM==='ios'&&/Safari/.test(UA)&&!/CriOS|FxiOS|EdgiOS|GSA\//.test(UA)&&!!document.querySelector('meta[name="apple-itunes-app"]');
 try{if(parseInt(localStorage.getItem(SNOOZE_KEY),10)>Date.now())dismissed=true}catch{}
 bar.setAttribute('aria-label','Get the FishCare AI app');
 bar.hidden=true;
 const root=document.documentElement;
 function update(){
  bar.hidden=dismissed||!shown()||modal.open||root.classList.contains('fc-consent-open')||root.scrollHeight-innerHeight-scrollY<100;
 }
 bar.querySelector('[data-close]').addEventListener('click',()=>{
  dismissed=true;
  try{localStorage.setItem(SNOOZE_KEY,String(Date.now()+7*864e5))}catch{}
  trackApp('dismiss',id+'-sticky',MOBILE?STORE_NAME:'store_dialog');
  update();
 });
 addEventListener('scroll',update,{passive:true});addEventListener('resize',update);
 onView(bar,view);
 return update;
}
if(id==='field'){
(() => {
  const key = location.pathname.match(/^\/identify\/(reef|florida|gulf-of-mexico)-fish-identification\/?$/)?.[1];
  const hero = document.querySelector('main .hero');
  const chart = document.querySelector('table.id-chart');
  if (!key || !hero || !chart || document.querySelector('.fg-hero')) return;

  const reef = key === 'reef';
  const [region, headline, description, photo] = {
    reef: ['Reef', 'What did you see underwater?', 'Identify fish from snorkeling and diving photos and keep a personal log of your discoveries.', 'blue-tang'],
    florida: ['Florida', 'What fish did you catch in Florida?', 'From the Atlantic to the Gulf, compare your catch with local species and save your discoveries in the app.', 'snook'],
    'gulf-of-mexico': ['Gulf of Mexico', 'Just caught a fish?', 'Identify a Gulf fish from a photo and keep a record of your catches in the app.', 'red-snapper']
  }[key];
  const web = '<a class="fg-web" href="/identify/">Identify a fish in your browser →</a>';
  const app = '<a class="fg-buy" data-download>Get the Fish Identifier App ↗</a>';
  const make = (tag, cls, html) => {
    const el = document.createElement(tag);
    el.className = 'fg ' + cls;
    el.innerHTML = html;
    return el;
  };
  const rows = [...chart.querySelectorAll('tr')].filter(r => r.querySelector('img') && r.cells.length >= 4);
  const featured = rows.find(r => r.querySelector('img').src.includes('/'+photo+'.jpg')) || rows[0];
  if (!featured) return;
  function picture(row) {
    const img = row.querySelector('img').cloneNode();
    img.loading = 'eager';
    img.addEventListener('error', () => { img.hidden = true; });
    return img;
  }
  const title = row => row.cells[1].querySelector('strong')?.textContent || row.cells[1].textContent;
  const banner = make('section','fg-hero',`<div><small>Photo identification</small><h2>${headline}</h2><p>${description}</p>${app}${web}<p class="fg-free">iOS & Android · Free to download, subscription needed to identify</p></div><figure><figcaption>Species spotlight · <b></b></figcaption></figure>`);
  banner.querySelector('figure').prepend(picture(featured));
  banner.querySelector('b').textContent = title(featured);
  hero.querySelectorAll('.try-btn').forEach(a => a.hidden = true);
  hero.querySelectorAll('p').forEach(p => {
    if (p.querySelector('a[href*="apps.apple.com"]') && p.querySelector('a[href*="play.google.com"]')) p.hidden = true;
  });
  hero.after(banner);
  const glance = make('section','fg-glance','<h2>Species at a glance</h2><div class="fg-grid"></div>');
  for (const row of [featured,...rows.filter(r => r !== featured)].slice(0,3)) {
    const card = make('article','fg-card','<h3></h3><i></i><p></p>');
    card.prepend(picture(row));
    card.querySelector('h3').textContent = title(row);
    card.querySelector('i').textContent = row.querySelector('em')?.textContent || '';
    card.querySelector('p').textContent = row.cells[3].textContent;
    glance.lastElementChild.append(card);
  }
  banner.after(glance);
  const section = chart.closest('section') || chart.parentElement;
  const prompt = make('aside','fg-prompt','<b>Still not sure which fish it is?</b>'+web);
  section.after(prompt);

  const catalogs = {
    fishing: [
      ['Waterproof phone pouch','Protect your phone from spray on the boat.','waterproof phone pouch fishing'],
      ['Fish measuring board','Choose a length that fits your target species.','fishing measuring board'],
      ['Polarized sunglasses','Reduce surface glare when looking into the water.','polarized fishing sunglasses'],
      [region+' fish guide','Keep a waterproof field reference on hand.',region+' fish identification book']
    ],
    diving: [
      ['Underwater phone case','Check the depth rating and phone model before buying.','snorkeling underwater phone case'],
      ['Snorkeling mask','Look for a comfortable seal and clear side vision.','snorkeling mask'],
      ['Reef fish guide','Pick a waterproof guide for your dive region.','waterproof reef fish identification guide'],
      ['Underwater camera','Compare depth ratings and close-focus distances.','underwater diving camera']
    ],
    aquarium: [
      ['Salinity refractometer','Check the salinity of your reef aquarium.','reef salinity refractometer'],
      ['Marine test kit','Check which water parameters the kit measures.','marine aquarium test kit'],
      ['Reef aquarium light','Match coverage to the dimensions of your tank.','reef aquarium LED light'],
      ['Wave maker','Choose adjustable flow for your aquarium.','reef wave maker pump']
    ]
  };
  const gear = make('section','fg-gear',`${reef?'<h2>What brings you here?</h2><div class="fg-switch"><button data-mode="diving">Snorkeling &amp; Diving</button><button data-mode="aquarium">Reef Aquarium</button></div>':''}
    <h2 data-heading></h2><p class="fg-note">Paid links · As an Amazon Associate I earn from qualifying purchases. We haven’t tested these products. <a href="/affiliate-disclosure/">Affiliate disclosure</a></p><div aria-live="polite" class="fg-products"></div>`);
  gear.dataset.placement = 'identify-gear';
  function render(mode) {
    gear.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed', String(b.dataset.mode===mode)));
    gear.querySelector('[data-heading]').textContent = mode==='aquarium'?'Reef aquarium essentials':reef?'Gear for your next reef adventure':region+' fishing essentials';
    gear.lastElementChild.innerHTML = catalogs[mode].map(([name,desc,q],i)=>
      `<article class="fg-card"><small>0${i+1} / Gear guide</small><h3>${name}</h3><p>${desc}</p><a class="${i?'fg-alt':'fg-buy'}" data-category="${name.toLowerCase().replace(/[^a-z0-9]+/g,'-')}" aria-label="${name}: check prices on Amazon (paid link, opens in a new tab)" rel="sponsored nofollow noopener" target="_blank" href="https://www.amazon.com/s?k=${encodeURIComponent(q)}&amp;tag=fishcareai-20">Check prices on Amazon ↗</a></article>`).join('');
  }
  gear.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>render(b.dataset.mode));
  render(reef?'diving':'fishing');
  prompt.after(gear);
  const modal = make('dialog','fg-modal',`<form method="dialog"><button aria-label="Close">×</button></form><h2>Get FishCare AI</h2><p>Scan with your phone or choose your store.</p>${QRS}<a class="fg-alt" data-store="ios">App Store ↗</a> <a class="fg-alt" data-store="android">Google Play ↗</a>`);
  const bar = make('aside','fg-bar','<img src="/assets/fishcare-icon.svg" alt=""><div><b>FishCare AI</b><br>Identify fish from photos</div><a class="fg-buy" data-download>Get App ↗</a><button aria-label="Dismiss" data-close>×</button>');
  document.body.append(modal,bar);
  setupDialog(modal);
  const cta = banner.querySelector('[data-download]');
  onView(banner, setupLaunch(cta,'hero',modal));
  setupBar(bar, () => cta.getBoundingClientRect().bottom<0, modal, setupLaunch(bar.querySelector('[data-download]'),'sticky',modal))();
})();

}else{
function setupWater(card){
 const result=document.querySelector('#calc-result');
 const hero=document.createElement('aside');
 hero.id='water-app';
 hero.innerHTML=`<img src="/assets/fishcare-icon.svg" alt=""><div><strong>Track your water tests over time</strong><span>FishCare AI · 30 days of water history free</span></div>`;
 const launch=card.querySelector('[data-launch]').cloneNode();
 launch.dataset.launch='hero';
 launch.textContent='Get the app ↗';
 hero.append(launch);
 document.querySelector('.hero-meta').after(hero);

 document.querySelector('.tool-intro').insertAdjacentHTML('afterend','<a class="water-skip" href="#water-gear">Need test readings? Find a freshwater test kit ↓</a>');
 const old=document.querySelector('[data-shop-links="shop-water-parameter-checker"]');
 if(!old)return hero;
 const kit=old.querySelector('a[data-category]');
 const gear=document.createElement('aside');
 gear.id='water-gear';
 // Not data-shop-links: shop-links.js would count this box a second time.
 gear.dataset.placement=old.dataset.shopLinks;
 gear.innerHTML=`<div class="wg-top"><div><small>Freshwater · Equipment</small><h2>What do you need to measure?</h2></div><a href="https://www.fishcareai.com/affiliate-disclosure/">Paid links ↗</a></div>
 <div class="wg-options" role="group" aria-label="Select a test"></div>
 <div class="wg-row"><div class="wg-image" aria-hidden="true"></div><div aria-live="polite"><small class="wg-label"></small><h3></h3><p></p></div><div class="wg-action"></div></div>
 <div class="wg-note">As an Amazon Associate I earn from qualifying purchases. We haven’t tested these products.</div>`;
 old.replaceWith(gear);
 const options=[
  ['Water chemistry','API Freshwater Master Test Kit','Measures pH, ammonia, nitrite and nitrate. You’ll need separate tests for temperature and GH.',kit.href,'api-test-kit','Check price on Amazon ↗'],
  ['Temperature','Aquarium thermometer','Check the actual water temperature in °F or °C, independent of your heater setting.','aquarium digital thermometer','thermometer','Compare on Amazon ↗'],
  ['Hardness (GH)','Freshwater GH test kit','Look for a general hardness test that reports degrees of hardness (dGH). KH alone measures something different.','freshwater aquarium GH test kit','gh-test','Compare on Amazon ↗']
 ];
 const icons=[
 ['#f1c856','#77dacb','#ff9572','#b7a2ff'].map((c,i)=>`<g transform="translate(${8+i*22},6)"><rect y="10" width="16" height="64" rx="8" fill="#c8eaff" opacity=".85"/><rect x="3" y="${25+i*5}" width="10" height="${46-i*5}" rx="5" fill="${c}"/><rect x="-2" y="4" width="20" height="12" rx="3" fill="#7295b2"/><path d="M2 25h5m-5 9h5m-5 9h5" stroke="#174052"/></g>`).join(''),
 '<rect x="42" y="7" width="16" height="62" rx="8" fill="#d8edff"/><circle cx="50" cy="68" r="16" fill="#d8edff"/><path d="M50 35v34" stroke="#f47552" stroke-width="7"/><circle cx="50" cy="68" r="11" fill="#f47552"/><path d="M62 18h12m-12 10h7m-7 10h12m-12 10h7" stroke="#bde9ff" stroke-width="3"/>',
 '<path d="M50 5Q18 44 18 56a32 32 0 0 0 64 0Q82 44 50 5" fill="#66dad6"/><text x="50" y="65" text-anchor="middle" font-size="24" font-weight="750" fill="#073044">GH</text>'
 ];
 let selected=-1;
 const buttons=options.map(([name],i)=>{
   const b=document.createElement('button');b.type='button';b.textContent=name;
   b.onclick=()=>select(i);
   gear.querySelector('.wg-options').append(b);return b;
 });
 function select(i){
  selected=i;
  buttons.forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));
  const [,title,desc,url,category,label]=options[i];
  gear.querySelector('.wg-image').innerHTML='<svg viewBox="0 0 100 94">'+icons[i]+'</svg>';
  gear.querySelector('h3').textContent=title;
  gear.querySelector('p').textContent=desc;
  gear.querySelector('.wg-label').textContent=['4 of 6 parameters','Temperature · °F / °C','General hardness · dGH'][i];
  const a=kit.cloneNode();
  a.setAttribute('aria-label',title+': '+label.replace(' ↗','')+' (paid link, opens in a new tab)');
  a.href=i?'https://www.amazon.com/s?k='+encodeURIComponent(url)+'&tag=fishcareai-calc-20':url;
  a.dataset.category=category;a.textContent=label;

  gear.querySelector('.wg-action').replaceChildren(a);
 }
 select(0);
 function sync(){
  if(result.dataset.analyzed!=='true')return;
  card.querySelector('.cp-title').textContent='How will your next test compare?';
  card.querySelector('.cp-desc').textContent='Enter today’s readings in FishCare AI to compare them with your next test. Readings aren’t transferred automatically.';
  const flagged=PARAMS.filter(p=>getStatus(p,+calcVals[p.k])!=='good');
  const active=flagged.find(p=>!['temp','gh'].includes(p.k))||flagged[0];
  const index=active?.k==='temp'?1:active?.k==='gh'?2:0;
  if(selected!==index)select(index);
 }
 new MutationObserver(sync).observe(result,{attributes:true,attributeFilter:['data-analyzed']});
 card.querySelector('.cp-title').textContent='See your water history in FishCare AI';
 card.querySelector('.cp-desc').textContent='Log each test in the app and compare pH, ammonia and nitrate before and after water changes.';
 card.querySelector('[data-launch]').textContent='Get the app & start a log ↗';
 return hero;
}

if(id==='betta'){
(()=>{
 const original=document.querySelector('[data-shop-links="shop-betta-fish-care"]');
 const partner=document.querySelector('[data-shop-links="partner-betta-fish-care"]');
 if(!original||!partner)return;
 const kit=original.querySelector('a[data-category]').cloneNode(true);
 const chewy=partner.querySelector('a[data-category]').cloneNode(true);
 const section=(id,content)=>{
  const el=document.createElement('aside');
  el.className='betta-shop';el.id=id;el.innerHTML=content;
  return el;
 };
 const tank=section('betta-gear',`
  <div class="bs-copy"><small>Betta essentials · Paid links</small>
  <h3>Build a comfortable home for one betta</h3>
  <div class="bs-choices" role="group" aria-label="Choose equipment"></div>
  <div class="bs-item" aria-live="polite"><strong></strong><p></p></div>
  <div class="bs-actions"></div>
  <div class="bs-note">As an Amazon Associate I earn from qualifying purchases. We may also earn a commission from Chewy. <a href="https://www.fishcareai.com/affiliate-disclosure/">Disclosure</a></div></div>`);
 const options=[
 ['Tank','5+ gallon aquarium with a lid','Choose a covered tank with room for a heater and a gentle filter. Check the capacity before buying.','5 gallon aquarium kit with lid','betta-tank'],
 ['Filter','Gentle sponge filter','Choose a model rated for your tank. Check whether the air pump and tubing are included.','small aquarium sponge filter with air pump','sponge-filter'],
 ['Heater','Adjustable aquarium heater','Match the heater to your tank volume and check the temperature with a separate thermometer.','adjustable aquarium heater for betta tank','heater'],
 ['Food','Small betta pellets','Look for food formulated for bettas and a pellet size your fish can swallow.','small betta fish pellets','betta-food']
 ];
 const category=kit.dataset.category, destination=chewy.href;
 const choices=options.map(([name],i)=>{
  const b=document.createElement('button');b.type='button';b.textContent=name;
  tank.querySelector('.bs-choices').append(b);
  b.onclick=()=>select(i);return b;
 });
 function select(i){
  const [name,title,text,query,key]=options[i];
  choices.forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)));
  tank.querySelector('strong').textContent=title;
  tank.querySelector('p').textContent=text;
  kit.textContent='Check prices on Amazon ↗';
  kit.setAttribute('aria-label',name+': check prices on Amazon (paid link, new tab)');
  const url=new URL(kit.href);url.searchParams.set('k',query);kit.href=url.href;
  kit.dataset.category=i?key:category;
  const store=new URL(destination);
  if(store.searchParams.has('u'))store.searchParams.set('u','https://www.chewy.com/s?query='+encodeURIComponent(query));
  chewy.href=store.href;
 }
 chewy.textContent='Visit Chewy ↗';chewy.setAttribute('aria-label','Shop at Chewy (paid link, new tab)');
 kit.className='bs-primary';chewy.className='bs-secondary';
 tank.querySelector('.bs-actions').append(kit,chewy);
 select(0);
 tank.dataset.placement='shop-betta-fish-care';chewy.dataset.placement='partner-betta-fish-care';
 original.replaceWith(tank);partner.remove();
 const live=section('live-bettas',`
  <div class="bs-photo"><span>Example fish · Not a listing</span></div>
  <div class="bs-copy"><small>Live fish · Betta splendens</small>
  <h3>Ready to choose your betta?</h3>
  <p>Once your tank is cycled, browse individual fish by color and fin type. Check shipping to your area and the seller’s live arrival policy before ordering.</p>
  <div class="bs-actions"><a class="bs-primary" data-category="live-betta-directory" href="https://imperialtropicals.com/discount/FISHCAREAI?aff=34" target="_blank" rel="sponsored nofollow noopener">Browse Imperial Tropicals ↗</a><a class="bs-secondary" href="https://www.fishcareai.com/guides/betta-fish-care/types/">Compare fin types →</a></div>
  <div class="bs-note">Paid link · We may earn a commission from Imperial Tropicals. Check current betta availability.</div></div>`);
 live.dataset.placement='fish-guide-betta';
 const photo=document.querySelector('img[alt^="Blue betta"]');
 if(photo)live.querySelector('.bs-photo').prepend(photo.cloneNode());
 else live.querySelector('.bs-photo').remove();
 const before=document.querySelector('#beginners');
 if(!before)return;
 before.before(live);
 const jump=document.createElement('div');jump.className='bs-links';
 jump.innerHTML='<a href="#betta-gear">Shop equipment ↓</a><a href="#live-bettas">Shop live fish ↓</a>';
 document.querySelector('h1').after(jump);
})();

}
(()=>{
const pages={
 guides:['Care routines','Turn a care guide into a weekly routine','Set feeding and water change reminders for your tank. Keep a record of what you did and when.','Set up my care plan','care-plans','Get care reminders','Free to download · FishCare Plus subscription','main .fc-intro'],
 betta:['Betta care','When was your last water change?','Give your betta a care schedule. Log water changes and check what’s due next in FishCare AI.','Plan my betta care','care-plans','Plan your betta care','Free to download · FishCare Plus subscription','#tank-size'],
 compatibility:['Tank mates','Check more than one pair','Add the fish you already keep to a tank in FishCare AI. Check a possible addition against your current community.','Check my tank mates','freshwater-home','Check your tank mates','Free to download · FishCare Plus subscription','.sec'],
 pair:['Tank mates','Looking for a different match?','Keep your betta and goldfish in separate setups. Check other candidates against the fish in your tank before bringing them home.','Check other tank mates','freshwater-home','Compare other tank mates','Free to download · FishCare Plus subscription','main > .card'],
 tools:['Aquarium log','Keep your readings in one place','Log pH, ammonia and nitrate over time. Compare readings before and after a water change.','Start my tank log','water-history','Track water changes','Free to download · FishCare Plus subscription','.main > .group'],
 water:['Water history','How will your next test compare?','Enter today’s readings in FishCare AI and compare them with your next test. The website does not transfer results automatically.','Start my water log','water-history','Compare your water tests','Free to download · FishCare Plus subscription','#calc-result'],
 health:['Health checks','Keep track of changing symptoms','Record what you notice and follow a care plan over time. For urgent concerns, contact an aquatic veterinarian.','Start a health check','health-check-symptoms','Track symptoms over time','First check free · Full plan needs FishCare Plus','#symptoms'],
 spots:['Betta health','Are the spots changing?','Record changes in your betta’s appearance and behavior. Review your notes at the next check or share them with your vet.','Track my betta’s symptoms','health-check-result','Track changes in your betta','First check free · Full plan needs FishCare Plus','#seek-help']
};
const [label,title,desc,cta,shot,short,note,selector]=pages[id];
const group={betta:'guides',pair:'compatibility',water:'tools',spots:'health'}[id]||id;
const app='/app/';
const main=document.createElement('aside');
main.id='care-promo';
main.style.setProperty('--ocean',({guides:'#126a69',compatibility:'#24549a',tools:'#0b7287',health:'#305674'})[group]);
main.innerHTML=`<div class="cp-body"><div class="cp-copy"><div class="cp-kicker">FishCare AI &nbsp; / &nbsp; ${label}</div><div class="cp-title" role="heading" aria-level="2">${title}</div><div class="cp-desc">${desc}</div><div class="cp-buttons"><a data-launch="card">${cta} ↗</a><a class="cp-more" href="${app}">Explore the app →</a></div><span class="cp-note">iOS &amp; Android · ${note}</span></div><div class="cp-shot"><img src="/assets/app-screens/fishcare-app-${shot}.webp" alt="FishCare AI app screen: ${label}" loading="lazy"></div></div>`;
const modal=document.createElement('dialog');modal.id='care-store';
modal.innerHTML=`<button aria-label="Close">×</button><strong>Get FishCare AI</strong><span class="cp-note">Scan with your phone camera, or choose your store.</span>${QRS}<div class="cp-buttons"><a data-store="ios">App Store ↗</a><a class="cp-more" data-store="android">Google Play ↗</a></div><span class="cp-note">${note}</span>`;
modal.querySelector('button').onclick=()=>modal.close();
const bar=document.createElement('aside');bar.id='care-float';
bar.innerHTML=`<img src="/assets/fishcare-icon.svg" alt=""><span>${short}</span><a data-launch="sticky">Get App ↗</a><button aria-label="Dismiss" data-close>×</button>`;
document.body.append(modal,bar);
setupDialog(modal);

const anchor=document.querySelector(selector);
// The static box this card replaces. Hidden, not removed: on /fish-health React owns it.
const old=document.querySelector('[data-app-cta]');
if(old)old.style.setProperty('display','none','important');
for(const el of id==='water'?[main,setupWater(main)]:[main]){
 const a=el.querySelector('[data-launch]');
 onView(el,setupLaunch(a,a.dataset.launch,modal));
}
main.querySelector('.cp-more').addEventListener('click',()=>trackApp('click',id+'-card','app_page','Explore the app'));
const launch=bar.querySelector('[data-launch]');
const update=setupBar(bar,()=>main.isConnected&&main.getBoundingClientRect().bottom<0,modal,setupLaunch(launch,'sticky',modal));
function place(){
 if(main.isConnected)return;
 if(!anchor){const h=document.querySelector('main h2')||document.querySelector('h1');if(h)h.after(main);}
 else if(['betta','spots','health'].includes(id))anchor.before(main);
 else anchor.after(main);
 update();
}
place();
})();

}
const boxes='.fg-gear,.betta-shop,#water-gear';
document.addEventListener('click',e=>{
 const a=e.target.closest('a[rel~="sponsored"]'),box=a?.closest(boxes);
 if(box)emit('buying_box_click',{placement:a.dataset.placement||box.dataset.placement,product_id:'category:'+a.dataset.category,
  position:[...box.querySelectorAll('a[data-category]')].indexOf(a)+1,link_type:'affiliate',transport_type:'beacon'});
});
if('IntersectionObserver' in window){
 // A quarter is enough: the stacked phone layouts are taller than the screen.
 const seen=new IntersectionObserver(es=>es.forEach(e=>{
  if(!e.isIntersecting)return;
  seen.unobserve(e.target);
  emit('buying_box_view',{placement:e.target.dataset.placement,link_type:'affiliate',
   product_ids:[...e.target.querySelectorAll('a[data-category]')].map(a=>'category:'+a.dataset.category).join(',')});
 }),{threshold:.25});
 document.querySelectorAll(boxes).forEach(el=>seen.observe(el));
}
})();

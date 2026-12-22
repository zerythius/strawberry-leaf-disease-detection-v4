/* Streamlit v2. No remote code, trackers or persistent browser storage. */
const icons = {
  scan: '<path d="M8 3H5a2 2 0 0 0-2 2v3m13-5h3a2 2 0 0 1 2 2v3M3 16v3a2 2 0 0 0 2 2h3m8 0h3a2 2 0 0 0 2-2v-3M2.5 12h19"/>',
  book:'<path d="M12 6C9 4 5 4 2 5v14c3-1 7-1 10 1 3-2 7-2 10-1V5c-3-1-7-1-10 1Zm0 0v14"/>',
  history:'<path d="M3 5v5h5M3.4 10a9 9 0 1 1 .8 6M12 7v5l3 2"/>',
  help:'<circle cx="12" cy="12" r="9.5"/><path d="M9 9a3 3 0 1 1 5 2c-1 .8-2 1-2 2.5M12 17h.01"/>',
  upload:'<path d="M7 18H6a4.5 4.5 0 0 1-.6-9 6.7 6.7 0 0 1 13-.5 4.9 4.9 0 0 1-.4 9.6h-1M12 21V10m-4 4 4-4 4 4"/>',
  gallery:'<rect x="3" y="3" width="18" height="18" rx="3"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="m20.5 16-5.4-5.4a1.5 1.5 0 0 0-2.2 0L4 19.5"/>',
  camera:'<path d="M4 7h3l2-3h6l2 3h3a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2Z"/><circle cx="12" cy="13" r="4"/>',
  sun:'<circle cx="12" cy="12" r="4.5"/><path d="M12 1v3m0 16v3M1 12h3m16 0h3M4.2 4.2l2.1 2.1m11.4 11.4 2.1 2.1m0-15.6-2.1 2.1M6.3 17.7l-2.1 2.1"/>',
  focus:'<path d="M8 3H5a2 2 0 0 0-2 2v3m13-5h3a2 2 0 0 1 2 2v3M3 16v3a2 2 0 0 0 2 2h3m8 0h3a2 2 0 0 0 2-2v-3"/><circle cx="12" cy="12" r="4"/>',
  leaf:'<path d="M20.5 3c-2.6 2.4-5.4 2.3-9 2.8-7.2 1-9 8.4-5.4 12.1S17 20.8 19.3 15C21 11 20.5 6.5 20.5 3Z"/><path d="M3 21 15 10"/>',
  sprout:'<path d="M12 21v-6.6M12 17C12 9.8 6.4 9 2 9c.2 5 3 8 10 8Zm0-4c6.2 0 10-4.2 10-10-7 0-10 4-10 10Z"/>',
  light:'<path d="M9 18h6m-5 3h4m-5-6c0-2-4-3-4-7a7 7 0 0 1 14 0c0 4-4 5-4 7"/>',
  check:'<path d="m5 12 4.5 4.5L19 7"/>',
  checkCircle:'<circle cx="12" cy="12" r="9.5"/><path d="m8 12 3 3 5-6"/>',
  info:'<circle cx="12" cy="12" r="9.5"/><path d="M12 11v5m0-9h.01"/>',
  close:'<path d="m6 6 12 12M6 18 18 6"/>',
  right:'<path d="m9 5 7 7-7 7"/>',
  arrow:'<path d="M4 12h16m-6-6 6 6-6 6"/>',
  back:'<path d="M4 12h16M10 6l-6 6 6 6"/>',
  again:'<path d="M3 5v5h5m-5 0a9 9 0 1 1 1 7"/>',
  trash:'<path d="M3 6h18m-16 0 1 15h12l1-15M9 6V3h6v3m-5 4v7m4-7v7"/>',
  chart:'<path d="M4 4v16h16M8 16v-5m5 5V6m5 10v-3"/>',
  eye:'<path d="M2 12S6 5 12 5s10 7 10 7-4 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
  shield:'<path d="M12 2 4 5v6c0 5 4 9 8 11 4-2 8-6 8-11V5l-8-3Z"/><path d="m8 12 3 3 5-6"/>',
  flip:'<path d="M21 6v5h-5M3 18v-5h5m-5 0a9 9 0 0 0 17 3M21 11A9 9 0 0 0 4 8"/>'
};
const icon = (key, size=20) => `<svg aria-hidden="true" width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${icons[key]}</svg>`;
const logo = `<svg class="berry-logo" aria-hidden="true" width="37" height="40" viewBox="0 0 40 44">
<path fill="#d84645" d="M4 16C6 8 14 9 20 12c10-5 18 0 16 10-1.5 8-10 20-16 20S5 30 4 22q-.8-3 0-6"/>
<path fill="#20694a" d="M18 10Q8 8 6 2c7-.5 11 2 14 7Q20 3 27 0q1 5-4 10 6-4 14-2-4 6-12 6l4 5q-6-1-9-5-3 5-9 5l4-5Q7 15 2 9q7-3 16 1"/>
<g stroke="#ffefca" stroke-linecap="round" stroke-width="2.5"><path d="m10 22 .4 1m10-3v1m9 1-.4 1M15 28l.4 1m9-1-.4 1m-4 5v1"/></g></svg>`;
const escapeHtml = s => String(s ?? '').replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pct = value => (value*100).toLocaleString('id-ID', {minimumFractionDigits:2,maximumFractionDigits:2})+'%';
const tips = [
  ['sun','Gunakan cahaya alami','Hindari bayangan dan silau.'],
  ['focus','Pastikan foto tajam','Fokuskan kamera pada gejala.'],
  ['leaf','Satu objek per foto','Pilih satu daun, bunga, atau buah.']
];
const guide = () => tips.map(([ic,h,p])=>`<div class="tip"><div>${icon(ic,23)}</div><section><h3>${h}</h3><p>${p}</p></section></div>`).join('');
const samples = [['anthracnose_fruit_rot','Buah'],['leaf_spot','Daun'],['blossom_blight','Bunga'],['ragu','Foto ulang']];
const readFile = file => new Promise((resolve,reject)=>{
  const reader=new FileReader();
  reader.onload=()=>resolve(reader.result);
  reader.onerror=()=>reject(Error('Foto tidak dapat dibuka.'));
  reader.readAsDataURL(file);
});
const timeLabel = stamp => new Date(stamp).toLocaleString('id-ID',{day:'numeric',month:'short',hour:'2-digit',minute:'2-digit'});
function navbar(s) {
  const links=[['home','scan','Periksa'],['library','book','Pustaka'],['history','history','Riwayat']];
  return `<header><div class="wrap bar">
    <button class="brand" data-act="home" aria-label="BerryScan, beranda">${logo}BerryScan</button>
    <nav aria-label="Navigasi utama">${links.map(([id,ic,label])=>`<button data-act="${id}" ${s.view===id||(s.view==='result'&&id==='home')?'aria-current="page"':''}>${icon(ic,19)}${label}</button>`).join('')}</nav>
    <button class="outline help" data-act="guide">${icon('help',18)}Panduan</button>
  </div></header>`;
}
function home(d,s) {
  const subject=d.modern?'daun, bunga, atau buah':'daun';
  return `<section class="hero"><div class="wrap hero-in">
    <div class="hero-copy">
      <div class="eyebrow">${icon('sprout',19)} SKRINING TANAMAN</div>
      <h1>Periksa kondisi <em>stroberi</em></h1>
      <p>Kenali gejala pada ${subject} stroberi dari satu foto dan dapatkan saran penanganan awal.</p>
    </div><div class="specimen" aria-hidden="true"></div>
  </div></section>
  <main class="wrap main-grid">
    <section class="panel uploader" aria-label="Foto tanaman">
      <div class="drop" id="drop">
        <div class="cloud">${icon('upload',33)}</div>
        <h2>Unggah foto tanaman</h2>
        <p class="droptext"><span>Tarik foto ke sini atau pilih dari perangkat</span></p>
        <div class="actions">
          <button class="primary" data-act="pick">${icon('gallery')} Pilih foto</button>
          <button class="outline" data-act="camera">${icon('camera')} Buka kamera</button>
        </div>
        <div class="fine">JPG, PNG, WebP, BMP <span>·</span> Maks. ${d.limit} MB</div>
      </div>
      ${s.error?`<div class="error" role="alert">${icon('info')}<span>${escapeHtml(s.error)}</span></div>`:''}
      ${Object.keys(d.samples).length ? `<div class="examples">
        <div><strong>Coba foto contoh</strong><p>Pilih satu untuk diperiksa</p></div>
        <div class="thumbs">${samples.filter(([k])=>d.samples[k]).map(([k,label])=>`<button data-act="sample" data-key="${k}" aria-label="Contoh ${label.toLowerCase()}" title="${label}"><img src="${d.samples[k]}" alt=""></button>`).join('')}</div>
      </div>`:''}
    </section>
    <aside class="panel tips">
      <h2>Tips foto yang baik</h2>${guide()}
      <button class="text-btn" data-act="guide">Lihat panduan lengkap ${icon('arrow',18)}</button>
    </aside>
  </main>`;
}
function library(d,s) {
  const groups={Daun:['angular_leafspot','leaf_spot','leaf_scorch','calciumdeficiency','powdery_mildew_leaf'],Bunga:['blossom_blight'],Buah:['gray_mold','anthracnose_fruit_rot','powdery_mildew_fruit']};
  const labels=d.labels.filter(k=>!k.startsWith('bukan_'));
  const filter=s.filter||'Semua';
  return `<main class="wrap inner-page"><h1>Pustaka kondisi</h1><p class="lead">Pelajari ciri umum pada bagian tanaman dan langkah awal yang bisa dilakukan.</p>
    <div class="filters" role="group" aria-label="Bagian tanaman">${['Semua',...Object.keys(groups).filter(k=>groups[k].some(l=>labels.includes(l)))].map(x=>`<button data-act="filter" aria-pressed="${filter===x}" data-key="${x}">${x}</button>`).join('')}</div>
    <div class="catalog">${labels.filter(k=>filter==='Semua'||groups[filter]?.includes(k)).map(k=>`
    <button class="panel entry" data-act="entry" data-key="${escapeHtml(k)}">
      ${d.samples[k]?`<img alt="" src="${d.samples[k]}">`:icon('leaf',36)}
      <div><h3>${escapeHtml(d.info[k].nama)}</h3><p>${escapeHtml(d.info[k].gejala)}</p></div>${icon('right',16)}
    </button>`).join('')}</div>
    <small class="catalog-src">Contoh visual dari dataset penelitian. Gejala serupa dapat memiliki penyebab berbeda.</small></main>`;
}
const statusTitle = (d,a)=>a.status==='tidak yakin'?'Foto perlu diulang':d.info[a.label]?.nama||a.label;
function historyPage(d,s) {
  return `<main class="wrap inner-page"><div class="split"><h1>Riwayat</h1>
    ${s.recent.length?`<button class="outline" data-act="clear">${icon('trash',17)} Hapus semua</button>`:''}</div>
    <p class="lead">Hingga 10 pemeriksaan terakhir di tab ini. Riwayat hilang saat halaman dimuat ulang.</p>
    ${s.recent.length?s.recent.map((a,i)=>`<button class="panel past" data-act="open" data-key="${i}">
    <img alt="" src="${a.preview}"><div><h3>${escapeHtml(statusTitle(d,a))}</h3><p>${timeLabel(a.time)} · ${escapeHtml(a.source)}</p></div>
    <strong>${pct(a.max)}</strong>${icon('right',17)}</button>`).join(''):`<section class="panel empty"><div class="cloud">${icon('history',30)}</div><h2>Belum ada pemeriksaan</h2><p>Hasil pemeriksaan foto akan muncul di sini.</p><button class="primary" data-act="home">Periksa foto</button></section>`}
  </main>`;
}
function details(item) {
  return `<div class="advice"><h3>${icon('eye',19)} Ciri umum</h3><p>${escapeHtml(item.gejala)}</p>
    <h3>${icon('sprout',19)} Saran awal</h3><p>${escapeHtml(item.saran)}</p></div>`;
}
function resultPage(d,s) {
  const a=s.current, unsure=a.status==='tidak yakin', accepted=a.status==='diterima', item=d.info[a.label];
  const scoring=Object.entries(a.scores).sort((x,y)=>y[1]-x[1]);
  const head=accepted?(a.label==='healthy'?'Hasil skrining':'Dugaan kondisi'):unsure?'Keyakinan rendah':'Objek tidak sesuai';
  return `<main class="wrap inner-page result ${accepted?'':'uncertain'}">
    <div class="split result-head"><h1>Hasil pemeriksaan</h1><button class="outline" data-act="home">${icon('again',18)} Periksa foto lain</button></div>
    <div class="result-grid">
      <section class="panel source"><div class="photo"><img src="${a.preview}" alt="Foto tanaman yang diperiksa"></div>
        <div class="metadata"><strong>${escapeHtml(a.source)}</strong><span>${a.width} × ${a.height} px</span></div>
      </section>
      <article class="panel diagnosis">
        <div class="eyebrow">${icon(accepted?'scan':'info',17)} ${head}</div>
        <h2>${escapeHtml(statusTitle(d,a))}</h2>
        <div class="meter-title"><span>Skor keyakinan model</span><b>${pct(a.max)}</b></div>
        <div class="meter"><span style="width:${100*a.max}%"></span><i style="left:${d.threshold*100}%"></i></div>
        <small>Ambang penerimaan ${pct(d.threshold)}</small>
        ${unsure?`<div class="advice"><h3>${icon('focus')} Coba sudut lain</h3><p>Skor tertinggi masih di bawah ambang. Dekatkan kamera ke gejala, gunakan cahaya merata, lalu tunggu fokus terkunci.</p>
          <button class="primary" data-act="camera">${icon('camera')} Foto ulang</button> <button class="outline" data-act="pick">Pilih foto lain</button></div>`:details(item)}
        <details><summary>${icon('chart',18)} Lihat semua skor ${icon('right',17)}</summary>
          <p>Skor menunjukkan pilihan relatif model di antara ${d.labels.length} kelas. ${unsure?'Belum ada kelas yang mencapai ambang.':''}</p>
          ${scoring.map(([k,v])=>`<div class="score-line"><span>${escapeHtml(d.info[k].nama)}</span><b>${v>0&&v<0.00005?'&lt;0,01%':pct(v)}</b></div><div class="meter mini"><span style="width:${100*v}%"></span></div>`).join('')}
        </details>
      </article>
    </div>
    <div class="note">${icon('info',18)} <span>Hasil ini untuk skrining awal. Konfirmasikan penyebab gejala dengan penyuluh sebelum menentukan penanganan.</span></div>
  </main>`;
}
function dialogInner(d,kind,key) {
  const title=t=>`<div class="split"><h2 id="modal-title">${escapeHtml(t)}</h2><button aria-label="Tutup" class="close" data-act="close">${icon('close')}</button></div>`;
  if(kind==='camera')return title("Ambil foto")+`<div class="video"><video autoplay playsinline muted></video><span role="status">Menyiapkan kamera…</span></div>
    <div class="actions"><button class="primary" disabled data-act="capture">${icon('camera')} Ambil foto</button><button class="outline" data-act="flip" aria-label="Ganti kamera">${icon('flip')}</button></div>
    <button class="text-btn" data-act="pick">Pilih dari perangkat ${icon('arrow',17)}</button>`;
  if(kind==='clear')return title('Hapus riwayat?')+`<p>Semua foto dan hasil di riwayat tab ini akan dihapus.</p><div class="actions"><button class="outline" data-act="close">Batal</button><button class="primary" data-act="confirm">Hapus riwayat</button></div>`;
  if(kind==='entry')return title(d.info[key].nama)+(d.samples[key]?`<img class="example-full" src="${d.samples[key]}" alt="Contoh kondisi">`:'')+details(d.info[key])+(d.samples[key]?`<button class="primary" data-act="sample" data-key="${escapeHtml(key)}">${icon('scan')} Periksa contoh ini</button>`:'');
  if(kind==='model')return title('Tentang BerryScan')+`<p>Prototipe penelitian KSM Ristek UIN Walisongo untuk skrining awal kondisi tanaman stroberi.</p>
    <dl>${[['Model','MobileNetV2 · TFLite'],['Mesin',d.local?'LiteRT.js · Offline':'Streamlit · Python'],['Versi',d.run],['Kelas',d.labels.length],['Input','224 × 224 RGB'],['Ambang',pct(d.threshold)],['Kalibrasi',d.calibrated?'Temperature scaling':'Tidak aktif']].map(([k,v])=>`<div><dt>${k}</dt><dd>${escapeHtml(v)}</dd></div>`).join('')}</dl>
    <p>${!d.neg?'Model belum dilatih untuk menolak objek di luar kategori stroberi. ':''}Kinerja pada foto kebun independen masih perlu diuji.</p>`;
  return title('Panduan pemeriksaan')+`<div class="guide-tips">${guide()}</div>
    <h3>Bagaimana membaca hasilnya?</h3><p>Model membandingkan foto dengan ${d.labels.length} kelas. Bila skor tertinggi di bawah ${pct(d.threshold)}, ambil foto baru. Skor tinggi tetap perlu dikonfirmasi dengan penyuluh.</p>
    <h3>Bagaimana foto diproses?</h3><p>${d.local?'Model berjalan di browser ini. Foto tidak dikirim ke server.':'Foto dikirim ke server aplikasi untuk diperiksa. Saat aplikasi dijalankan di laptop sendiri, pemrosesan berlangsung di laptop.'} Riwayat hanya ada selama sesi di tab ini.</p>
    <button data-act="model" class="text-btn">Tentang model ${icon('arrow',17)}</button>`;
}
function appendShell(root,d,s) {
  const build={home,library,history:historyPage,result:resultPage}[s.view];
  root.innerHTML=`<div class="shell">${navbar(s)}
    ${d.modern?'':'<div class="legacy">Model lama aktif. Hanya gunakan foto daun stroberi.</div>'}
    ${build(d,s)}
    <footer class="wrap"><div>${icon('shield',17)}<span>${s.view==='result'?'BerryScan · KSM Ristek UIN Walisongo':'Skrining awal. Konfirmasikan gejala dengan penyuluh.'}</span></div>
    <button data-act="model">Tentang model ${icon('info',15)}</button></footer>
    <input hidden type="file" accept=".png,.jpg,.jpeg,.webp,.bmp" aria-label="Berkas foto">
    <dialog aria-labelledby="modal-title"></dialog>
    ${s.busy?`<div class="busy" role="status"><section><div class="spinner"></div><strong>Memeriksa foto…</strong><button class="text-btn" data-act="cancel">Batal</button></section></div>`:''}
  </div>`;
}
export default function render({parentElement,data:d,setTriggerValue}) {
  const root=parentElement.querySelector('#berry');
  if(!root)return;
  const s=parentElement._berry ||= {view:'home',recent:[],facing:'environment'};
  const get=q=>root.querySelector(q);
  const stopCamera=()=>{
    s.cameraStep=(s.cameraStep||0)+1;
    if(s.stream)s.stream.getTracks().forEach(t=>t.stop());
    s.stream=null;
  };
  function close(){
    stopCamera();
    const el=get('dialog');
    if(el?.open)el.close();
  }
  function navigate(view, error=''){
    close();
    s.view=view;
    s.error=error;
    if(view!=='result')s.current=null;
    appendShell(root,d,s);
    const area=document.querySelector('[data-testid="stMain"]');
    if(area)area.scrollTop=0;
    if(window.scrollY)window.scrollTo(0,0);
    root.querySelector('h1')?.setAttribute('tabindex','-1');
    root.querySelector('h1')?.focus({preventScroll:true});
  }
  function finish(){
    s.busy=false;
    clearTimeout(s.timer);
    s.pending=null;
  }
  function consume(a){
    if(!a||!s.pending||a.id!==s.pending.id)return false;
    const current={...s.pending,...a};
    finish();
    if(a.error){navigate('home',a.error);return true}
    s.current=current;
    s.recent.unshift(current);
    s.recent.length=Math.min(10,s.recent.length);
    navigate('result');
    return true;
  }
  if(!consume(d.answer)&&!get('.shell'))appendShell(root,d,s);
  function show(kind,key){
    close();
    const el=get('dialog');
    el.innerHTML=dialogInner(d,kind,key);
    el.oncancel=stopCamera;
    el.showModal();
  }
  async function camera(){
    show('camera');
    const step=s.cameraStep;
    const video=get('video'), status=get('.video span');
    try{
      if(!navigator.mediaDevices?.getUserMedia)throw Error('unavailable');
      const stream=await navigator.mediaDevices.getUserMedia({
        video:{facingMode:{ideal:s.facing},width:{ideal:1920},height:{ideal:1440}},audio:false
      });
      if(step!==s.cameraStep||!video.isConnected){stream.getTracks().forEach(t=>t.stop());return}
      s.stream=stream;
      video.srcObject=stream;
      await video.play();
      if(step!==s.cameraStep)return;
      status.hidden=true;
      get('[data-act="capture"]').disabled=false;
      get('[data-act="flip"]').hidden=(await navigator.mediaDevices.enumerateDevices()).filter(x=>x.kind==='videoinput').length<2;
    }catch(err){
      if(step!==s.cameraStep)return;
      stopCamera();status.hidden=false;
      status.textContent=err.name==='NotAllowedError'?'Akses kamera ditolak. Izinkan kamera melalui setelan browser atau pilih berkas.':'Kamera tidak tersedia. Gunakan localhost atau HTTPS, atau pilih foto dari perangkat.';
      get('[data-act="capture"]').disabled=true;
      get('[data-act="flip"]').hidden=true;
    }
  }
  function capture(){
    const v=get('video');
    if(!v?.videoWidth)return;
    const c=document.createElement('canvas');
    c.width=v.videoWidth;c.height=v.videoHeight;
    c.getContext('2d').drawImage(v,0,0);
    send(c.toDataURL('image/jpeg',0.95),'Kamera');
  }
  async function send(url,source) {
    if(s.busy)return;
    close();
    s.error='';
    const id=Date.now().toString(36)+'_'+Math.random().toString(36).slice(2,11);
    s.pending={id,time:Date.now(),source,preview:''};
    s.busy=true;
    appendShell(root,d,s);
    try{
      const image=new Image();
      image.src=url;
      await image.decode();
      if(id!==s.pending?.id)return;
      if(image.naturalWidth*image.naturalHeight>50000000)throw Error('Foto terlalu besar. Pilih foto di bawah 50 megapiksel.');
      // Only a downscaled preview is kept in the tab. Send original bytes for inference.
      const scale=Math.min(1,1152/Math.max(image.naturalWidth,image.naturalHeight));
      const c=document.createElement('canvas');
      c.width=Math.max(1,Math.round(image.naturalWidth*scale));c.height=Math.max(1,Math.round(image.naturalHeight*scale));
      c.getContext('2d').drawImage(image,0,0,c.width,c.height);
      s.pending.preview=(scale<1||url.length>1600000)?c.toDataURL('image/jpeg',0.9):url;
      s.timer=setTimeout(()=>{
        if(s.pending?.id===id){finish();navigate('home','Waktu pemeriksaan habis. Periksa koneksi ke aplikasi lalu coba lagi.')}
      },45000);
      setTriggerValue('scan',{id,photo:url.slice(url.indexOf(',')+1)});
    }catch(e){
      if(s.pending?.id!==id)return;
      finish();navigate('home',e.message?.startsWith('Foto terlalu')?e.message:'Foto tidak terbaca. Coba berkas JPG, PNG, WebP, atau BMP lain.');
    }
  }
  async function choose(files){
    if(!files?.length||s.busy)return;
    if(files.length!==1){navigate('home','Pilih satu foto saja untuk setiap pemeriksaan.');return}
    const f=files[0];
    if(!/\.(jpe?g|png|webp|bmp)$/i.test(f.name)||!/^image\/(jpe?g|png|webp|bmp|x-ms-bmp)$/i.test(f.type)&&f.type){
      navigate('home','Format tidak didukung. Pilih JPG, PNG, WebP, atau BMP.');return;
    }
    if(f.size>d.limit*1024**2){navigate('home',`Ukuran foto melebihi ${d.limit} MB. Coba perkecil berkas.`);return}
    try{
      const url=await readFile(f);
      await send(url,'Unggahan');
    }catch{navigate('home','Foto tidak dapat dibuka. Silakan pilih foto lain.')}
  }
  root.onclick=e=>{
    const btn=e.target.closest('[data-act]');
    if(!btn){
      if(e.target===get('dialog')){
        const b=e.target.getBoundingClientRect();
        if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)close();
      }
      return;
    }
    const {act,key}=btn.dataset;
    if(s.busy&&act!=='cancel')return;
    switch(act){
      case 'home':case 'history':case 'library':navigate(act);break;
      case 'filter':s.filter=key;appendShell(root,d,s);get('[aria-pressed="true"]').focus({preventScroll:true});break;
      case 'close':close();break;
      case 'guide':case 'clear':case 'entry':case 'model':show(act,key);break;
      case 'confirm':s.recent=[];navigate('history');break;
      case 'open':s.current=s.recent[Number(key)];navigate('result');break;
      case 'pick':close();get('input').click();break;
      case 'camera':camera();break;
      case 'capture':capture();break;
      case 'flip':s.facing=s.facing==='user'?'environment':'user';camera();break;
      case 'sample':send(d.samples[key],'Foto contoh');break;
      case 'cancel':finish();navigate('home');break;
    }
  };
  root.onchange=e=>{if(e.target.type==='file')choose(e.target.files)};
  root.ondragover=e=>{e.preventDefault();get('#drop')?.classList.add('dragging')};
  root.ondragleave=e=>{if(!get('#drop')?.contains(e.relatedTarget))get('#drop')?.classList.remove('dragging')};
  root.ondrop=e=>{
    e.preventDefault();get('#drop')?.classList.remove('dragging');
    if(s.view==='home'&&!get('dialog')?.open)choose(e.dataTransfer.files);
  };
  if(!s.watch){
    s.watch=new MutationObserver(()=>{if(!root.isConnected){stopCamera();s.watch.disconnect();s.watch=null}});
    s.watch.observe(document.body,{subtree:true,childList:true});
    window.addEventListener('pagehide',stopCamera,{once:true});
  }
}

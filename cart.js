/* Local enquiry cart. No prices, payment processing or personal-data storage. */
(() => {
  'use strict';
  const KEY = 'ss-art-temple-cart-v1';
  const WA = 'https://wa.me/916375755651';
  const validId = /^[A-Z]{2}-\d{2}$/;
  const safeQty = value => Math.min(99, Math.max(1, Math.floor(Number(value) || 1)));
  const $ = (selector, node = document) => node.querySelector(selector);
  const create = (tag, className, value) => {
    const el = document.createElement(tag);
    if (className) el.className = className;
    if (value !== undefined) el.textContent = value;
    return el;
  };
  const readCart = () => {
    try {
      const data = JSON.parse(localStorage.getItem(KEY) || '{}');
      return Object.fromEntries(Object.entries(data || {}).filter(([id, q]) => validId.test(id) && Number.isFinite(Number(q)) && Number(q)>0).map(([id, q]) => [id, safeQty(q)]));
    } catch { return {}; }
  };
  let cart = readCart();
  let toastTimer;
  function notify(message) {
    const toast = $('.cart-toast');
    if (!toast) return;
    toast.textContent = message;
    toast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { toast.hidden = true; }, 3000);
  }
  function updateIndicators() {
    const count = Object.values(cart).reduce((a, b) => a + b, 0);
    document.querySelectorAll('[data-cart-count]').forEach(node => { node.textContent = String(count); });
    document.querySelectorAll('.cart-link').forEach(node => node.setAttribute('aria-label', 'Shopping cart, ' + count + ' selected pieces'));
    document.querySelectorAll('[data-add-cart]').forEach(button => {
      const selected = Boolean(cart[button.dataset.addCart]);
      button.hidden = false;
      button.classList.toggle('is-added', selected);
      button.setAttribute('aria-pressed', String(selected));
      button.textContent = selected ? 'Added · View cart' : 'Add to cart';
    });
  }
  function save(next) {
    try {
      localStorage.setItem(KEY, JSON.stringify(next));
      cart = next;
      updateIndicators();
      return true;
    } catch {
      notify('Your browser is blocking cart storage. Enable it or enquire via WhatsApp.');
      return false;
    }
  }
  document.addEventListener('click', event => {
    const button = event.target.closest('[data-add-cart]');
    if (!button) return;
    const id = button.dataset.addCart;
    if (!validId.test(id)) return;
    cart = readCart();
    if (cart[id]) {
      const link = $('.cart-link');
      if (link) window.location.assign(link.href);
      return;
    }
    if (save({...cart, [id]: 1})) notify('Design added to your cart.');
  });
  updateIndicators();
  window.addEventListener('pageshow', () => { cart = readCart(); updateIndicators(); if (window.ssCartRefresh) window.ssCartRefresh(); });
  window.addEventListener('storage', event => {
    if (event.key === KEY || event.key === null) {
      cart = readCart();
      updateIndicators();
      if (window.ssCartRefresh) window.ssCartRefresh();
    }
  });

  const inventoryNode = $('#cart-inventory');
  if (!inventoryNode) return;
  let inventory;
  try { inventory = new Map(JSON.parse(inventoryNode.textContent).map(p => [p.id, p])); }
  catch { notify('The catalogue could not load. Please refresh or contact the workshop.'); return; }
  const empty = $('#cart-empty'), layout = $('#cart-layout'), items = $('#cart-items'), summary = $('#cart-summary');
  const form = $('#checkout-form'), review = $('#checkout-review'), links = $('#whatsapp-links');
  const downloads = $('#sheet-downloads'), sheetStatus = $('#sheet-status'), shareButton = $('#share-sheet');
  const phone = $('#checkout-phone');
  let revision = 0, photoFiles = [], objectURLs = [], fullMessage = '';
  const selection = () => Object.entries(cart).filter(([id]) => inventory.has(id)).map(([id, quantity]) => ({...inventory.get(id), quantity}));
  function resetReview() {
    revision++;
    form.hidden = false; review.hidden = true;
    links.replaceChildren(); downloads.replaceChildren();
    shareButton.hidden = true; sheetStatus.textContent = '';
    objectURLs.forEach(url => URL.revokeObjectURL(url));
    objectURLs = []; photoFiles = []; fullMessage = '';
  }
  function renderCart() {
    resetReview();
    const selected = selection();
    // Drop outdated design IDs, so no missing product is ever submitted.
    const updated = Object.fromEntries(selected.map(p => [p.id,p.quantity]));
    if (Object.keys(updated).length !== Object.keys(cart).length) {
      save(updated);
      notify('An unavailable design was removed from your cart.');
    }
    items.replaceChildren();
    empty.hidden = selected.length !== 0; layout.hidden = selected.length === 0;
    const count = selected.reduce((a, p) => a + p.quantity, 0);
    summary.textContent = selected.length + (selected.length === 1 ? ' design' : ' designs') + ' · ' + count + (count === 1 ? ' piece' : ' pieces');
    for (const product of selected) {
      const row = create('article', 'cart-item');
      const photoLink = create('a','cart-thumbnail'); photoLink.href = product.detail;
      const img = create('img'); img.src = product.thumb; img.alt = product.name; img.loading='lazy'; photoLink.append(img);
      const info = create('div','cart-item-info');
      const name = create('a','cart-item-name',product.name); name.href = product.detail;
      const price = create('p','muted','Quotation on request');
      const controls = create('div','quantity-controls');
      const decrease=create('button','quantity-button','−'); decrease.type='button'; decrease.setAttribute('aria-label','Decrease quantity');
      const increase=create('button','quantity-button','+'); increase.type='button'; increase.setAttribute('aria-label','Increase quantity');
      const quantity=create('input','quantity-input'); quantity.type='number'; quantity.min='1'; quantity.max='99'; quantity.value=String(product.quantity); quantity.setAttribute('aria-label','Quantity for '+product.name);
      decrease.disabled = product.quantity <= 1; increase.disabled = product.quantity >= 99;
      const change = q => { if (save({...cart,[product.id]:safeQty(q)})) renderCart(); };
      decrease.addEventListener('click', () => change(product.quantity-1));
      increase.addEventListener('click', () => change(product.quantity+1));
      quantity.addEventListener('change', () => change(quantity.value));
      controls.append(decrease,quantity,increase);
      const remove=create('button','remove-item','Remove'); remove.type='button';
      remove.addEventListener('click', () => { const next={...cart}; delete next[product.id]; if(save(next)) renderCart(); });
      info.append(name,price,controls,remove); row.append(photoLink,info); items.append(row);
    }
  }
  window.ssCartRefresh = renderCart;
  renderCart();

  function phoneCheck() {
    const value=phone.value.trim();
    const digits=value.replace(/\D/g,'');
    phone.setCustomValidity(value && (!/^\+?[0-9 ()-]+$/.test(value) || digits.length<7 || digits.length>15) ? 'Enter a valid phone or WhatsApp number.' : '');
  }
  phone.addEventListener('input',phoneCheck);
  const waUrl = text => WA+'?text='+encodeURIComponent(text);

  // Native WhatsApp click-to-chat accepts text only. Every item includes a public
  // direct photo URL; large orders are split into complete, labelled drafts.
  function makeDrafts(header, lines, order) {
    const chunks=[]; let group=[];
    for (const line of lines) {
      if (group.length && waUrl(header+'\n\n'+[...group,line].join('\n\n')).length>5500) {
        chunks.push(group); group=[];
      }
      group.push(line);
    }
    if(group.length) chunks.push(group);
    return chunks.map((chunk,i) => (chunks.length>1 ? 'Enquiry '+order+' · Part '+(i+1)+' of '+chunks.length+'\n' : '')+header+'\n\n'+chunk.join('\n\n'));
  }

  form.addEventListener('submit', event => {
    event.preventDefault(); phoneCheck();
    if (!form.reportValidity()) return;
    for (const field of form.querySelectorAll('[required]')) {
      if (!String(field.value).trim()) { field.setCustomValidity('Please complete this field.'); field.reportValidity(); field.addEventListener('input',()=>field.setCustomValidity(''),{once:true}); return; }
    }
    const selected = selection();
    if (!selected.length) { renderCart(); return; }
    const details = Object.fromEntries([...new FormData(form)].map(([k,v]) => [k,String(v).trim()]));
    const reference = 'SS-'+Date.now().toString(36).toUpperCase();
    const header = [
      'Hello SS Art Temple, I would like a quotation for my selected designs.',
      'Enquiry: '+reference,
      'Name: '+details.name,
      'Mobile / WhatsApp: '+details.phone,
      details.email && 'Email: '+details.email,
      'Delivery address: '+details.address,
      details.city+', '+details.state+' '+details.pin+', '+details.country,
      details.notes && 'Requirements: '+details.notes,
      'Selected designs: '+selected.length+' · Total pieces: '+selected.reduce((n,p)=>n+p.quantity,0),
      'Please confirm availability, dimensions, price and delivery.'
    ].filter(Boolean).join('\n');
    const lines=selected.map(p => p.name+' × '+p.quantity+'\nPhoto: '+p.photo);
    fullMessage = header+'\n\n'+lines.join('\n\n');
    const drafts=makeDrafts(header,lines,reference);
    links.replaceChildren();
    for (let i=0;i<drafts.length;i++) {
      const a=create('a','btn whatsapp-send',drafts.length===1?'Send enquiry on WhatsApp':'Open WhatsApp · Part '+(i+1)+' of '+drafts.length);
      a.href=waUrl(drafts[i]); a.target='_blank'; a.rel='noopener noreferrer'; links.append(a);
    }
    $('#checkout-review-note').textContent = drafts.length>1
      ? 'Your selection is large. Send all '+drafts.length+' WhatsApp drafts to the workshop. Each includes your details and the relevant photo links.'
      : 'Review and send your message to +91 63757 55651. Every selected product has a direct photo link in the draft.';
    form.hidden=true; review.hidden=false;
    links.firstElementChild?.focus();
    const current = ++revision;
    sheetStatus.textContent='Preparing your photo sheet…';
    prepareSheets(selected, details, reference, current);
  });
  $('#edit-checkout').addEventListener('click', () => { resetReview(); $('#checkout-name').focus(); });
  $('#copy-enquiry').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(fullMessage); notify('Enquiry copied.'); }
    catch { notify('Copy is not available in this browser. Use the WhatsApp link.'); }
  });

  // Generate actual JPG attachment(s) locally. No customer data is sent to a
  // server while creating them; only the already-public product photos load.
  function loadPhoto(src) {
    return new Promise(resolve => {
      const im = new Image();
      let timer = setTimeout(()=>resolve(null),10000);
      im.onload=()=>{ clearTimeout(timer); resolve(im); };
      im.onerror=()=>{ clearTimeout(timer); resolve(null); };
      im.src=src;
    });
  }
  function textLines(ctx,text,maxWidth) {
    const output=[];
    for (const paragraph of String(text).split(/\n/)) {
      let line='';
      for (const word of paragraph.split(/\s+/)) {
        if (ctx.measureText((line?line+' ':'')+word).width>maxWidth && line) { output.push(line); line=''; }
        if (ctx.measureText(word).width>maxWidth) {
          for (const char of word) {
            if (ctx.measureText(line+char).width>maxWidth) { output.push(line); line=''; }
            line+=char;
          }
        } else line += (line?' ':'')+word;
      }
      output.push(line);
    }
    return output;
  }
  async function prepareSheets(selected, details, ref, current) {
    try {
      const groups=[];
      for(let i=0;i<selected.length;i+=6) groups.push(selected.slice(i,i+6));
      const files=[];
      let missing=0;
      for(let index=0;index<groups.length;index++) {
        if(current!==revision)return;
        const group=groups[index], photos=await Promise.all(group.map(p=>loadPhoto(p.src)));
        if(current!==revision)return;
        const canvas=document.createElement('canvas'), ctx=canvas.getContext('2d');
        if(!ctx)throw new Error('Canvas unavailable');
        canvas.width=1100;
        const info=[
          'Name: '+details.name,'WhatsApp: '+details.phone,
          details.email?'Email: '+details.email:'',
          'Delivery: '+details.address+', '+details.city+', '+details.state+' '+details.pin+', '+details.country,
          details.notes?'Requirements: '+details.notes:''
        ].filter(Boolean);
        ctx.font='24px system-ui,sans-serif';
        const lines=info.flatMap(line=>textLines(ctx,line,1000));
        const top=150+lines.length*32+30;
        const rowHeight=375;
        canvas.height=top+Math.ceil(group.length/2)*rowHeight+65;
        ctx.fillStyle='#faf7ef';ctx.fillRect(0,0,canvas.width,canvas.height);
        ctx.fillStyle='#532e27';ctx.fillRect(0,0,canvas.width,118);
        ctx.fillStyle='#fffaf0';ctx.font='bold 39px Georgia,serif';ctx.fillText('SS Art Temple · Design enquiry',44,53);
        ctx.font='24px system-ui,sans-serif';ctx.fillText(ref+'  |  Sheet '+(index+1)+' of '+groups.length,44,89);
        ctx.fillStyle='#302b26';ctx.font='24px system-ui,sans-serif';
        lines.forEach((line,i)=>ctx.fillText(line,44,155+i*32));
        group.forEach((p,i)=>{
          const x=44+(i%2)*524,y=top+Math.floor(i/2)*rowHeight,w=490,h=300;
          ctx.fillStyle='#efeae0';ctx.fillRect(x,y,w,h);
          const im=photos[i];
          if(im){ const scale=Math.min(w/im.naturalWidth,h/im.naturalHeight); const iw=im.naturalWidth*scale,ih=im.naturalHeight*scale; ctx.drawImage(im,x+(w-iw)/2,y+(h-ih)/2,iw,ih); }
          else{missing++;ctx.fillStyle='#635d54';ctx.font='24px system-ui,sans-serif';ctx.fillText('See photo link in enquiry',x+14,y+150);}
          ctx.fillStyle='#302b26';ctx.font='bold 23px system-ui,sans-serif';
          const caption=textLines(ctx,p.name+' × '+p.quantity,w);
          caption.slice(0,2).forEach((line,j)=>ctx.fillText(line,x,y+h+30+j*25));
        });
        ctx.fillStyle='#635d54';ctx.font='21px system-ui,sans-serif';ctx.fillText('Quotation request · Makrana, Rajasthan · +91 63757 55651',44,canvas.height-25);
        const blob=await new Promise(resolve=>canvas.toBlob(resolve,'image/jpeg',0.88));
        if(!blob)throw new Error('Could not create photo sheet');
        if(current!==revision)return;
        const name=ref+'-photos-'+(index+1)+'.jpg';
        const file=new File([blob],name,{type:'image/jpeg'}); files.push(file);
        const url=URL.createObjectURL(blob); objectURLs.push(url);
        const a=create('a','underlink sheet-link',groups.length===1?'Download photo sheet (JPG)':'Download photo sheet '+(index+1)+' (JPG)');
        a.href=url;a.download=name;downloads.append(a);
      }
      if(current!==revision)return;
      photoFiles=files;
      sheetStatus.textContent=missing?'Some photos could not load. Their direct links are included in WhatsApp.':'Photo sheet ready. Attach it to the workshop chat if you want to send actual images.';
      if(navigator.canShare && navigator.share && navigator.canShare({files:photoFiles})) shareButton.hidden=false;
    } catch {
      if(current===revision)sheetStatus.textContent='Photo sheet could not be created on this browser. The WhatsApp draft still includes every product photo link.';
    }
  }
  shareButton.addEventListener('click', async () => {
    if(!photoFiles.length || !navigator.share)return;
    try { await navigator.share({files:photoFiles,title:'SS Art Temple design enquiry',text:'Please select the SS Art Temple WhatsApp contact (+91 63757 55651).'}); }
    catch(error) { if(error.name!=='AbortError')notify('Sharing failed. Download the photo sheet and attach it in WhatsApp.'); }
  });
})();

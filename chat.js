/* Two-question WhatsApp enquiry assistant. No external script or stored customer data. */
(() => {
  'use strict';
  const widget=document.querySelector('.chat-widget');
  if(!widget)return;
  const panel=widget.querySelector('#chat-panel');
  const openBtn=widget.querySelector('#chat-toggle');
  const closeBtn=widget.querySelector('#chat-close');
  const stages=['one','two','three'].map(n=>widget.querySelector('#chat-stage-'+n));
  const send=widget.querySelector('#chat-send');
  const SESSION='ss-art-chat-shown-v1';
  let chosenCategory='',chosenIntent='',timer;
  function remember(){try{sessionStorage.setItem(SESSION,'1');}catch{}}
  function shown(){try{return sessionStorage.getItem(SESSION)==='1';}catch{return false;}}
  function open(manual){
    clearTimeout(timer);remember();panel.hidden=false;openBtn.setAttribute('aria-expanded','true');openBtn.setAttribute('aria-label','Close enquiry assistant');
    // Never steal focus for the welcome popup.
    if(manual)closeBtn.focus({preventScroll:true});
  }
  function close(manual){
    clearTimeout(timer);remember();panel.hidden=true;openBtn.setAttribute('aria-expanded','false');openBtn.setAttribute('aria-label','Open enquiry assistant');
    if(manual)openBtn.focus({preventScroll:true});
  }
  function stage(n){
    stages.forEach((node,i)=>node.hidden=i!==n);
    const first=stages[n].querySelector('button,a');
    if(first)first.focus({preventScroll:true});
  }
  openBtn.hidden=false;
  openBtn.addEventListener('click',()=>panel.hidden?open(true):close(true));
  closeBtn.addEventListener('click',()=>close(true));
  widget.addEventListener('keydown',e=>{if(e.key==='Escape'&&!panel.hidden){e.preventDefault();close(true);}});
  widget.addEventListener('click',e=>{
    const category=e.target.closest('[data-chat-category]');
    const intent=e.target.closest('[data-chat-intent]');
    const back=e.target.closest('[data-chat-back]');
    if(category){
      chosenCategory=category.dataset.chatCategory;
      widget.querySelector('#chat-category-answer').textContent=chosenCategory;
      stage(1);
    }else if(intent){
      chosenIntent=intent.dataset.chatIntent;
      widget.querySelector('#chat-intent-answer').textContent=chosenIntent;
      const message='Hello SS Art Temple! I am interested in '+chosenCategory+'.\nI would like information about: '+chosenIntent+'.\nPlease help me with my enquiry.';
      send.href='https://wa.me/916375755651?text='+encodeURIComponent(message);
      stage(2);
    }else if(back){
      stage(back.dataset.chatBack==='one'?0:1);
    }
  });
  // Show once per browser session. Skip unsolicited popups on checkout.
  if(widget.dataset.autoChat==='true'&&!shown()){
    timer=setTimeout(()=>{
      if(document.visibilityState==='visible'&&!shown()&&!document.activeElement?.matches('input,textarea,select'))open(false);
      else remember();
    },1400);
  }
})();

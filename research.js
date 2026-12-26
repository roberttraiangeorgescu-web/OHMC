'use strict';
for (const el of document.querySelectorAll('.copy')) {
  if (!navigator.clipboard || !navigator.clipboard.writeText) continue;
  const code=el.querySelector('code');
  const btn=document.createElement('button');
  btn.type='button';
  btn.textContent='Copy';
  btn.setAttribute('aria-live','polite');
  btn.addEventListener('click',async()=>{
    try {
      await navigator.clipboard.writeText(code.textContent);
      btn.textContent='Copied';
    } catch { btn.textContent='Select text to copy'; }
    setTimeout(()=>{btn.textContent='Copy';},2800);
  });
  el.prepend(btn);
}
const choices=[...document.querySelectorAll('.options button')];
if(choices.length){
  const show=chosen=>{
    for(const choice of choices){
      const on=choice===chosen;
      choice.setAttribute('aria-pressed',String(on));
      document.getElementById(choice.getAttribute('aria-controls')).hidden=!on;
    }
  };
  choices.forEach(button=>button.addEventListener('click',()=>show(button)));
  show(choices[0]);
  document.querySelector('.options').hidden=false;
}

'use strict';
(() => {
  const controls = document.querySelector('#k-controls');
  if (!controls) return;
  const search = document.querySelector('#k-search');
  const green = document.querySelector('#k-green');
  const category = document.querySelector('#k-category');
  const season = document.querySelector('#k-season');
  const cards = [...document.querySelectorAll('.k-recipe')];
  const count = document.querySelector('#k-count');
  const empty = document.querySelector('#k-empty');
  const normalize = value => value.normalize('NFKC').replace(/[يى]/g,'ی').replace(/ك/g,'ک').replace(/[\u064b-\u065f\u200c]/g,'').trim().toLowerCase();
  const searchable = new Map(cards.map(card => [card,normalize(card.textContent)]));
  const update = () => {
    const query = normalize(search.value); let total = 0;
    cards.forEach(card => {
      card.hidden = !((green.value === 'all' || card.dataset.varieties.split(' ').includes(green.value)) && (category.value === 'all' || card.dataset.category === category.value) && (season.value === 'all' || card.dataset.season === season.value) && searchable.get(card).includes(query));
      if (!card.hidden) total++;
    });
    count.textContent = `${total.toLocaleString('fa-IR')} دستور آشپزی`; empty.hidden = total !== 0;
  };
  const reset = () => {search.value='';green.value=category.value=season.value='all';};
  const params = new URLSearchParams(location.search);
  [[green,'green'],[category,'category'],[season,'season']].forEach(([select,key])=>{if ([...select.options].some(o=>o.value===params.get(key))) select.value=params.get(key);});
  search.addEventListener('input',update); [green,category,season].forEach(el=>el.addEventListener('change',update));
  document.querySelector('#k-reset').addEventListener('click',()=>{reset();update();});
  const formatter=new Intl.NumberFormat('fa-IR',{maximumFractionDigits:2});
  cards.forEach(card=>{
    const serving=card.querySelector('.k-serving');
    const details=card.querySelector('details');
    serving.addEventListener('change',()=>{
      const n=Number(serving.value),base=Number(card.dataset.base);
      card.querySelector('.k-serving-count').textContent=formatter.format(n);
      card.querySelectorAll('[data-quantity]').forEach(item=>{item.textContent=formatter.format(Number(item.dataset.quantity)*n/base);});
    });
    card.querySelector('.k-servings').hidden=false;
    const share=card.querySelector('.k-share');share.hidden=false;
    share.addEventListener('click',async()=>{
      const url=new URL(location.pathname,location.origin);url.hash=card.id;
      const status=card.querySelector('.k-share-status');
      try {
        if(navigator.share){await navigator.share({title:card.querySelector('h3').textContent,url:url.href});status.textContent='';}
        else if(navigator.clipboard){await navigator.clipboard.writeText(url.href);status.textContent='پیوند کپی شد.';}
        else {status.textContent=url.href;}
      } catch(error){if(error.name!=='AbortError')status.textContent=url.href;}
    });
    const related=card.querySelector('.k-related');related.hidden=false;
    related.addEventListener('click',()=>{reset();green.value=related.dataset.related;update();location.hash='recipes';green.focus({preventScroll:true});});
    card.querySelector('.k-permalink').addEventListener('click',()=>{reset();update();details.open=true;});
  });
  const openTarget=()=>{
    const target=cards.find(card=>`#${card.id}`===location.hash);
    if(target){reset();update();target.querySelector('details').open=true;target.scrollIntoView({block:'start'});}
  };
  window.addEventListener('hashchange',openTarget);
  controls.hidden=false;update();openTarget();
})();

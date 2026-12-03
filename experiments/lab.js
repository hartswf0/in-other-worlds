/* Shared helpers for experiments 005 onward. No model code lives here. */
const $=id=>document.getElementById(id),NS='http://www.w3.org/2000/svg';
function S(p,n,a,t){const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);if(t!=null)e.textContent=t;if(p)p.appendChild(e);return e}
function H(tag,a,...kids){const e=document.createElement(tag);for(const k in a||{}){if(k==='text')e.textContent=a[k];else if(k.startsWith('on'))e[k]=a[k];else if(a[k]!==false&&a[k]!=null)e.setAttribute(k,a[k])}
  for(const c of kids.flat())if(c!=null)e.append(c);return e}
const pill=(t,c)=>H('span',{class:'k '+(c||''),text:t});
function rows(tb,data){tb.replaceChildren(...data.map(r=>H('tr',{},r.map((c,i)=>H(i?'td':'th',{},c instanceof Node?c:String(c))))))}
function rec(script,text){const s=script.textContent;$('rec').textContent='RULES AND MODEL (the code this page runs)\n'+s.slice(s.indexOf('/* BEGIN MODEL */')+17,s.indexOf('/* END MODEL */')).trim()+'\n\n'+text+'\nNo network requests, no generated imagery, no language model.'}

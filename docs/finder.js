'use strict';
// No third-party services. Keep every common value and every base as a decimal string.
(function () {
 const high='⁰¹²³⁴⁵⁶⁷⁸⁹', low='₀₁₂₃₄₅₆₇₈₉';
 function positive(s) {
  if(!/^\d+$/.test(s))return '';
  return s.replace(/^0+(?=\d)/,'');
 }
 function side(src) {
  let list=src.trim();
  if(['[]','()','{}'].includes(list.slice(0,1)+list.slice(-1)))list=list.slice(1,-1).trim();
  list=list.replace(/\\cdot|\\times/g,'×').replace(/^(\d+)\s*[×*]\s*[a-zA-Z]\s*\^(\d+)$/,'$1×$2');
  const count=list.match(/^(\d{1,2})\s*[×x*]\s*(\d+)$/i);
  if(count&&+count[1]>0&&+count[1]<=50) return Array(+count[1]).fill(+count[2]);
  const sum=list.match(/^\\sum_\{[a-z]:1\}\^\{?(\d{1,2})\}?\s*[a-z](?:_[a-z]|_\{[a-z]\})?\^\{?(\d+)\}?$/i);
  if(sum&&+sum[1]>0&&+sum[1]<=50)return Array(+sum[1]).fill(+sum[2]);
  if(/^\d+(?:(?:\s*[,;+]\s*|\s+)\d+)*$/.test(list))return list.split(/(?:\s*[,;+]\s*|\s+)/).map(Number);
  const terms=list.split(/\s*\+\s*/);
  return terms.map(z=>{
   const m=z.replace(/\s+/g,'').match(/^(?:[a-zA-Z\u0370-\u03ff]+(?:(?:_?\d+)|(?:_\{[a-zA-Z0-9]+\})|(?:_[a-zA-Z]))?|\d+)\^(?:\{(\d+)\}|(\d+))$/);
   if(!m)throw new Error('shape');
   return Number(m[1]||m[2]);
  });
 }
 function key(p,q){
  const k=u=>u.slice().sort((a,b)=>a-b).join(',');
  return [k(p),k(q)].sort().join('=');
 }
 function cn(s) {
  const m={'零':0,'一':1,'二':2,'两':2,'三':3,'四':4,'五':5,'六':6,'七':7,'八':8,'九':9};
  return s.replace(/[一二两三四五六七八九十]{1,3}/g,z=>{
   if(z in m)return m[z];
   if(z.includes('十')){const a=z.split('十');if(a.length===2)return (m[a[0]]||1)*10+(m[a[1]]||0)}
   return z;
  }).replace(/([0-9]+)个(?:正整数|整数|数)?(?:的)?(?:平方|二次方)/g,'$1×2')
    .replace(/([0-9]+)个(?:正整数|整数|数)?(?:的)?立方/g,'$1×3')
    .replace(/([0-9]+)个(?:正整数|整数|数)?(?:的)?([0-9]+)次[幂方]/g,'$1×$2')
    .replace(/平方/g,'2').replace(/立方/g,'3').replace(/(?:之和|的和|次幂和|次方和|次幂|次方|个数的|个数|的)/g,'');
 }
 function parse(raw){
  if(!raw||raw.length>500)throw new Error('shape');
  let s=raw.trim().replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹]+/g,z=>'^'+Array.from(z,c=>high.indexOf(c)).join('')).replace(/[₀₁₂₃₄₅₆₇₈₉]/g,z=>low.indexOf(z))
    .normalize('NFKC').replace(/[、，]/g,',').replace(/等于|等號|等号|等於|是|≡|==|→/g,'=').replace(/\*\*/g,'^')
    .replace(/\$|\\left|\\right|\\[,;!]|\u200b/g,'').trim();
  s=cn(s).replace(/(\\sum_\{[a-z])\s*=\s*1\}/gi,'$1:1}');
  const id=s.match(/^(?:#\s*|第\s*|题号\s*|case\s*)?(E[2-6])(?:\s*题)?$/i)||s.match(/^(?:#\s*|第\s*|题号\s*|case\s*)(\d+)(?:\s*题)?$/i);
  if(id)return {type:'case',id:positive(id[1])||id[1].toUpperCase()};
  const num=s.match(/^(?:N\s*=\s*)?(\d{1,3}(?:,\d{3})+|\d+)$/i);
  if(num)return {type:'value',n:positive(num[1].replace(/,/g,''))};
  const sides=s.split('=');
  if(sides.length===3&&/^\s*(?:N|[\d,]+)\s*$/i.test(sides[2]))sides.pop();
  if(sides.length!==2)throw new Error('shape');
  const p=side(sides[0]),q=side(sides[1]);
  if(!p.length||!q.length||p.length+q.length>60||[...p,...q].some(n=>!Number.isInteger(n)||n<2||n>9999))throw new Error('shape');
  return {type:'shape',key:key(p,q)};
 }
 const sourceRows=typeof window!=='undefined'?window.powerIndex:[];
 function parseIndex(rows) {
  const forms=new Map(),ids=new Map(),values=new Map(),bases=new Map();
  const append=(m,k,item)=>{if(!m.has(k))m.set(k,[]);m.get(k).push(item)};
  for(let [id,sig,ss,mins,count,root]of rows) {
   const [p,q]=sig.split('=').map(t=>t.split(',').map(Number));
   const valuesList=ss.split(',');
   const item={id,sig,p,q,ns:valuesList,mins,count,bucket:id[0]==='E'||Number(id)<90?'early':String(Math.floor(Number(id)/100)).padStart(3,'0')};
   if(ids.has(id)||forms.has(key(p,q)))throw new Error('duplicate case');
   ids.set(id,item);forms.set(key(p,q),item);
   valuesList.forEach((n,j)=>append(values,n,[item,j,'value']));
   if(root)root.split(',').forEach((n,j)=>append(bases,n,[item,j,'base']));
  }
  return {forms,ids,values,bases};
 }
 function special(k){
  if(k===key([6,6,6,6,6],[5]))return '5';
  if(k===key(Array(18).fill(6),[5]))return '18';
  if(k===key([2,7,12,24,36],[4]))return '2389';
  return '';
 }
 function find(parsed,db){
  if(parsed.type==='shape'){
   const item=db.forms.get(parsed.key);
   return {hits:item?[[item,0,'shape']]:[],other:special(parsed.key)};
  }
  if(parsed.type==='case'){
   const item=db.ids.get(parsed.id);return {hits:item?[[item,0,'case']]:[],other:parsed.id==='2389'?'2389':''};
  }
  let output=[],seen=new Set();
  for(let hit of [...(db.values.get(parsed.n)||[]),...(db.bases.get(parsed.n)||[])]){
   if(seen.has(hit[0].id))continue;
   output.push(hit);seen.add(hit[0].id);
  }
  if(output.length===0&&db.ids.has(parsed.n))output.push([db.ids.get(parsed.n),0,'case']);
  return {hits:output,other:''};
 }
 if(typeof module!=='undefined'&&module.exports){module.exports={parse,parseIndex,key,find};return}
 const $=id=>document.getElementById(id),box=$('query'),rs=$('results'),status=$('status');
 const langButton=$('lang'),sample=$('sample').cloneNode(true);
 const git='https://github.com/janahesse580-star/five-sixth-powers-1799123/blob/main/';
 let english=false,last='',run=0,active=null,db;
 const str=(zh,en)=>english?en:zh;
 const text=(tag,content,cl='')=>{const v=document.createElement(tag);v.textContent=content;if(cl)v.className=cl;return v};
 const link=(label,url,cl='')=>{const a=text('a',label,cl);a.href=url;return a};
 const group=(cl,...kids)=>{let z=text('div','',cl);z.append(...kids);return z};
 const number=s=>s.replace(/\B(?=(\d{3})+(?!\d))/g,',');
 const hrefFor=(a)=>'equations/'+a.bucket+'.html#'+a.id.toLowerCase();
 const letters='abcdefghijklmnopqrstuvwx';
 function formula(a){
  const h=text('h2','','math');const names=letters;
  function appendTerms(v,offset){
   for(let j=0;j<v.length;j++){
    if(j>0)h.append(' + ');
    h.append(names[offset+j],text('sup',String(v[j])));
   }
  }
  appendTerms(a.p,0);h.append(' = ');appendTerms(a.q,a.p.length);return h;
 }
 function language(){
  document.documentElement.lang=english?'en':'zh-Hans';
  document.querySelectorAll('[data-en]').forEach(t=>{if(!t.dataset.zh)t.dataset.zh=t.textContent;t.textContent=english?t.dataset.en:t.dataset.zh});
  langButton.textContent=english?'中文':'English';
  $('paper1').href=paperURL('primitive-minima');$('paper2').href=paperURL('divisibility-minimal');
 }
 function paperURL(dir,part='README'){return git+'papers/'+dir+'/'+part+(english?'.en':'')+'.md'}
 function variant(other) {
  const area=group('special');
  let title,desc,expr;
  if(other==='5'){
   title=str('五个六次幂等于一个五次幂','Five sixth powers equal a fifth power');
   desc=str('全部正整数解中，最小右底为 3,125。下式的底数有公因数 625。已核实右底不超过 3,125 时没有本原解，更大的情形仍未判定。','The least right-hand base among all positive solutions is 3,125. The bases have gcd 625. No primitive solution occurs through 3,125. Larger bases are not settled.');
   expr='5 × 625⁶ = 3125⁵';
  }else if(other==='18'){
   title=str('十八个六次幂等于一个五次幂','Eighteen sixth powers equal a fifth power');
   desc=str('全部正整数解中，最小右底为 9，公因数为 3。另一族有无穷多组公因数为 2 的整除极小解。','The least positive right-hand base is 9 with gcd 3. Another family contains infinitely many divisibility-minimal solutions with gcd 2.');
   expr='17 × 3⁶ + 6⁶ = 9⁵';
  }else{
   title=str('第 2389 题另外有十组整除极小解','Ten further divisibility-minimal solutions for case 2389');
   desc=str('下方主表列本原解。十组非本原表示和它们的整除检验见第二篇附录。','Primitive results follow below. The second paper gives ten nonprimitive assignments and checks their divisibility.');
  }
  area.append(text('h2',title));if(expr)area.append(text('div',expr,'math small'));
  area.append(text('p',desc),link(str('查看第二篇论文 ↗','Read the second paper ↗'),paperURL('divisibility-minimal',other==='2389'?'mixed-2389':'README')));
  return area;
 }
 function moreInfo(a,idx,kind){
  const early=a.bucket==='early';
  const note=kind==='base'?str('单项底数匹配','Single-term base'):kind==='value'?str('公共值匹配','Common value'):early?str('早期记录','Early record'):str('本原解','Primitive');
  let row=group('rowtop',group('',text('span',note,'tag'),link('#'+a.id,hrefFor(a),'index')),text('span',a.sig.replace('=',' = ')));
  let hit=idx>0;
  let datum=group('datum',
   group('',text('div',str('最小公共值','Least common value'),'label'),text('strong',number(a.ns[0]),'big')),
   group('',text('div',str('最小值的表示','Minimizers'),'label'),text('strong',a.mins+str(' 组',''),'big')),
   group('',text('div',str('全部收录','All listed'),'label'),text('strong',a.count+str(' 组',''),'big')));
  let node=group('result',row,formula(a),datum);
  if(hit)node.append(text('p',str('命中的公共值为 ','Matched common value ')+number(a.ns[idx])+(early?'':str('，排第 ',' · Rank ')+(idx+1)),'ranknote'));
  if(early&&a.count>1)node.append(text('p',str('早期记录只标出最小值。其余表示不保证次序连续。','Only the minimum is ranked in the early records. Other values may not be consecutive.'),'countnote'));
  const toggle=text('button',str('复制链接','Copy link'));
  toggle.type='button';
  toggle.addEventListener('click',async()=>{
   const u=new URL('index.html',location.href);u.searchParams.set('id',a.id);u.searchParams.set('lang',english?'en':'zh');
   try{await navigator.clipboard.writeText(u.href);toggle.textContent=str('链接已复制','Copied');setTimeout(()=>toggle.textContent=str('复制链接','Copy link'),1800)}
   catch{location.href=u.href}
  });
  let act=group('actions',link(str('查看原表 →','Open table →'),hrefFor(a)),link(str('GitHub 记录 ↗','GitHub record ↗'),git+'catalog/'+a.bucket+'.md#'+a.id.toLowerCase()),toggle);
  let detail=group('extra');
  if(location.protocol!=='file:'){
   detail.append(text('p',str('正在读取等式…','Loading identities…'),'label'));
   node.append(detail);
   readRows(a,detail,idx,run);
  }
  node.append(act);
  return node;
 }
 const pages=new Map();
 async function readRows(a,node,idx,token){
  try{
   if(!pages.has(a.bucket))pages.set(a.bucket,fetch('equations/'+a.bucket+'.html').then(r=>{if(!r.ok)throw Error('page');return r.text()}).then(h=>new DOMParser().parseFromString(h,'text/html')));
   const doc=await pages.get(a.bucket);
   if(token!==run)return;
   const t=doc.getElementById(a.id.toLowerCase()).querySelector('table').cloneNode(true);
   const rows=[...t.querySelectorAll('tbody tr')];
   if(rows.length!==a.count||rows[0].cells[1].textContent!==a.ns[0])throw Error('changed');
   const matched=rows.filter(r=>r.cells[1].textContent===a.ns[idx]);
   if(!matched.length)throw Error('changed');
   node.replaceChildren();
   for(let th of t.querySelectorAll('th'))th.textContent=th.textContent.split(' / ')[english?1:0]||th.textContent;
   if(english)t.querySelectorAll('tbody tr td:first-child').forEach(td=>td.textContent=td.textContent.split(' · ').at(-1));
   if(rows.length===1){
    const eq=matched[0].cells[2].cloneNode(true);
    const p=text('p','','math small');
    p.append(...Array.from(eq.childNodes));node.append(p);
   }else{
    for(const r of matched)r.classList.add('focus');
    if(rows.length>10){
      const show=t.cloneNode(true);
      for(const r of [...show.querySelectorAll('tbody tr')])if(!r.classList.contains('focus'))r.remove();
      if(matched.length<=10)node.append(group('scroller',show));
      const det=text('details','');det.append(text('summary',str('展开全部 '+rows.length+' 组表示','Show all '+rows.length+' representations')),group('scroller',t));node.append(det);
    }else node.append(group('scroller',t));
   }
  }catch{
   if(token===run){pages.delete(a.bucket);node.replaceChildren(text('p',str('可从下方原表直接查看完整等式。','Use the table link below for all identities.'),'label'))}
  }
 }
 function showEmpty(bad){
  let msg=group('empty',text('h2',bad?str('请检查输入格式','Check the input format'):str('当前索引未收录这道题','No matching record')),
   text('p',bad?str('试试 2,12,23 = 3,9，或使用 #1879 查题号。指数需为大于等于 2 的整数。','Try 2,12,23 = 3,9 or a case number such as #1879. Exponents must be integers of at least 2.'):str('这只说明当前收录范围内没有匹配项，不能据此判断方程无解。','A missing entry does not prove that the equation has no solutions.')),
   link(str('浏览全部分卷 →','Browse all volumes →'),'browse.html'));
  rs.append(msg);
 }
 function display(q,update=false){
  ++run;last=q.trim();rs.replaceChildren();status.textContent='';
  if(update&&location.protocol!=='file:'){
   const u=new URL(location.href);u.search='';u.hash='';
   if(last)u.searchParams.set('q',last);u.searchParams.set('lang',english?'en':'zh');
   if(location.href!==u.href)history.pushState(null,'',u);
  }
  if(!last){rs.append(sample.cloneNode(true));language();return}
  let parsed;
  try{parsed=parse(last)}catch{showEmpty(true);return}
  const found=find(parsed,db);active=found;
  if(found.other)rs.append(variant(found.other));
  if(!found.hits.length){if(!found.other)showEmpty(false);return}
  status.textContent=str('匹配 '+found.hits.length.toLocaleString('en-US')+' 种方程',found.hits.length.toLocaleString('en-US')+(found.hits.length===1?' equation':' equations'));
  let size=0;
  function render(){
   const list=found.hits.slice(size,size+8);
   for(let row of list)rs.append(moreInfo(...row));
   size+=list.length;
   if(size<found.hits.length){
    const rest=found.hits.length-size,more=text('button',str('查看更多（余 '+rest+' 题）','Show more ('+rest+' left)'),'more');
    more.onclick=()=>{more.remove();render()};rs.append(more);
   }
  }
  render();
 }
 function restore(){
  const p=new URLSearchParams(location.search);
  english=p.get('lang')==='en'||(!p.has('lang')&&!navigator.language.toLowerCase().startsWith('zh'));
  const entry=p.get('id');
  box.value=(entry?'#'+entry:p.get('q')||'').slice(0,500);
  language();display(box.value);
 }
 try{if(!sourceRows||!sourceRows.length)throw Error('missing');db=parseIndex(sourceRows)}catch{
  status.textContent='索引未能载入，请刷新页面或直接浏览下方分卷。 Index unavailable. Please reload or browse the volumes.';$('submit').disabled=true;return;
 }
 $('search').onsubmit=e=>{e.preventDefault();display(box.value,true)};
 box.addEventListener('search',()=>{if(!box.value&&last)display('',true)});
 document.querySelectorAll('[data-query]').forEach(t=>t.onclick=()=>{box.value=t.dataset.query;display(box.value,true)});
 $('how').onclick=()=>{$('tips').hidden=!$('tips').hidden;$('how').setAttribute('aria-expanded',String(!$('tips').hidden))};
 langButton.onclick=()=>{english=!english;language();display(last);if(location.protocol!=='file:'){const u=new URL(location.href);u.searchParams.set('lang',english?'en':'zh');history.replaceState(null,'',u)}};
 window.addEventListener('popstate',restore);restore();
})();

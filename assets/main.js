(function(){
var $=function(s,c){return (c||document).querySelector(s)},$$=function(s,c){return [].slice.call((c||document).querySelectorAll(s))};
var hd=$('.hd');
function sc(){if(hd&&!hd.classList.contains('always'))hd.classList.toggle('solid',scrollY>60)}
addEventListener('scroll',sc,{passive:true});sc();
var bg=$('.burger'),mn=$('.mnav');if(bg)bg.onclick=function(){mn.classList.toggle('on')};
/* hero slider */
var sl=$$('.sl'),i=0,tm;
function go(n){if(!sl.length)return;sl[i].classList.remove('on');i=(n+sl.length)%sl.length;sl[i].classList.add('on');var d=$('.dots b');if(d)d.textContent='0'+(i+1)}
function auto(){clearInterval(tm);tm=setInterval(function(){go(i+1)},6500)}
if(sl.length){var u=$('.arr .up'),d2=$('.arr .dn');u.onclick=function(){go(i-1);auto()};d2.onclick=function(){go(i+1);auto()};auto();go(0)}
/* carousel */
$$('.carwrap').forEach(function(w){var c=$('.car',w);$$('.carnav button',w).forEach(function(b,k){b.onclick=function(){c.scrollBy({left:(k?1:-1)*340,behavior:'smooth'})}})});
/* reveal */
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
$$('.rv').forEach(function(e){io.observe(e)});
/* counters */
var co=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var el=e.target,to=+el.dataset.to,t0=null;co.unobserve(el);(function st(t){if(!t0)t0=t;var p=Math.min((t-t0)/1400,1);el.firstChild.nodeValue=Math.round(to*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(st)})(performance.now())})},{threshold:.5});
$$('[data-to]').forEach(function(e){co.observe(e)});
/* shop: sidebar de filtros + busqueda + orden + paginador (12 / 6 en movil) */
var grid=$('#shopgrid'),pg=$('.pager'),sel=[],sq='',sort='d',page=1,orig=grid?$$('.pc[data-c]',grid):[];
function per(){return matchMedia('(max-width:900px)').matches?6:12}
function render(keep){if(!grid)return;var list=orig.slice();if(sort==='az')list.sort(function(a,b){return a.dataset.nm<b.dataset.nm?-1:1});if(sort==='za')list.sort(function(a,b){return a.dataset.nm<b.dataset.nm?1:-1});list.forEach(function(p){grid.appendChild(p)});
var all=list.filter(function(p){return(!sel.length||sel.some(function(c){return p.dataset.c.split(' ').indexOf(c)>-1}))&&(!sq||p.dataset.nm.indexOf(sq)>-1)}),n=per(),pages=Math.max(1,Math.ceil(all.length/n));if(!keep)page=1;if(page>pages)page=pages;
orig.forEach(function(p){p.style.display='none'});all.slice((page-1)*n,page*n).forEach(function(p){p.style.display='';p.classList.remove('pin');void p.offsetWidth;p.classList.add('pin')});
var sc=$('#sc');if(sc)sc.textContent=all.length;var se=$('#se');if(se)se.hidden=all.length>0;
if(pages<2){pg.innerHTML='';return}
var h='<button class="pb" data-pg="'+(page-1)+'"'+(page===1?' disabled':'')+' aria-label="Previous"><svg viewBox="0 0 24 24"><path d="M15 6l-6 6 6 6"/></svg></button>';for(var k=1;k<=pages;k++)h+='<button class="pb'+(k===page?' on':'')+'" data-pg="'+k+'">'+k+'</button>';h+='<button class="pb" data-pg="'+(page+1)+'"'+(page===pages?' disabled':'')+' aria-label="Next"><svg viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></svg></button><span class="pc2">'+((page-1)*n+1)+'–'+Math.min(page*n,all.length)+' of '+all.length+'</span>';pg.innerHTML=h}
$$('.ck input').forEach(function(c){c.onchange=function(){sel=$$('.ck input:checked').map(function(x){return x.value});render()}});
var qi=$('#sq');if(qi)qi.addEventListener('input',function(e){sq=e.target.value.toLowerCase().trim();render()});
var so2=$('#ss');if(so2)so2.onchange=function(){sort=so2.value;render()};
if(pg)pg.addEventListener('click',function(e){var b=e.target.closest('[data-pg]');if(!b||b.disabled)return;page=+b.dataset.pg;render(true);var t=$('.sbar');scrollTo({top:t.getBoundingClientRect().top+scrollY-100,behavior:'smooth'})});
if(grid){render();matchMedia('(max-width:900px)').addEventListener('change',function(){render()})}
/* heroes internos: titulo por letras */
$$('.ph-hero h1,.chero h1').forEach(function(h){words(h,true);var r=h.closest('section');requestAnimationFrame(function(){setTimeout(function(){r.classList.add('go')},150)})});
/* auto reveal escalonado */
$$('.pc,.fc,.st,.stp,.bc,.cc,.ck,.pf,.bt,.wy,.ci').forEach(function(e,k){if(!e.classList.contains('rv')&&!e.closest('.bsgrid[id]')){e.classList.add('rv');e.style.setProperty('--rd',k%3);io.observe(e)}});
/* parallax extra */
function par2(){$$('.par2 img,.par3 img').forEach(function(im){var r=im.parentNode.getBoundingClientRect();if(r.bottom<-50||r.top>innerHeight+50)return;var p=(r.top+r.height/2-innerHeight/2)/innerHeight;im.style.transform='translateY('+(p*-50)+'px) scale(1.12)'})}
addEventListener('scroll',par2,{passive:true});par2();
/* cantidad */
$$('[data-qm],[data-qp]').forEach(function(b){b.onclick=function(){var s=b.parentNode.querySelector('span'),v=+s.textContent+(b.hasAttribute('data-qp')?1:-1);s.textContent=Math.max(1,v)}});
/* quote list (enquiry basket) */
var K='abs_quote',dr=$('.dr'),ov=$('.ov');
function get(){try{return JSON.parse(localStorage.getItem(K))||[]}catch(e){return[]}}
function set(a){localStorage.setItem(K,JSON.stringify(a));draw()}
function draw(){var a=get();$$('.qc').forEach(function(e){e.textContent=a.length;e.style.display=a.length?'':'none'});
$$('.q[data-n]').forEach(function(b){var on=a.indexOf(b.dataset.n)>-1;b.classList.toggle('ok',on);if(!b.querySelector('svg'))b.textContent=on?'Added \u2713':'+ Quote'});
var ul=$('.dr ul');if(!ul)return;ul.innerHTML=a.length?a.map(function(n,k){return '<li><span>'+n+'</span><button data-r="'+k+'">Remove</button></li>'}).join(''):'<div class="em">Your quote list is empty.<br>Add the items you are interested in and call us for the best price.</div>';
var m=$('.dr .mail');if(m)m.href='contact.html?items='+encodeURIComponent(a.join(', '))}
document.addEventListener('click',function(e){
var q=e.target.closest('.q[data-n]');if(q){e.preventDefault();e.stopPropagation();var a=get(),n=q.dataset.n,k=a.indexOf(n);if(k>-1)a.splice(k,1);else a.push(n);set(a);return}
var r=e.target.closest('[data-r]');if(r){var a2=get();a2.splice(+r.dataset.r,1);set(a2);return}
if(e.target.closest('.open-q')){dr.classList.add('on');ov.classList.add('on');return}
if(e.target.closest('.close-q')||e.target===ov){dr.classList.remove('on');ov.classList.remove('on')}});
var so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');so.unobserve(e.target)}})},{threshold:.3});

/* split text */
function words(el,chars){var t=el.textContent.trim().split(/\s+/),k=0;el.setAttribute('aria-label',el.textContent.trim());el.innerHTML=t.map(function(w){var h=chars?w.split('').map(function(c){return '<span class="ch"><i style="--d:'+(k++)+'">'+c+'</i></span>'}).join(''):'<span class="w"><i style="--d:'+(k++)+'">'+w+'</i></span>';return chars?'<span style="display:inline-block;white-space:nowrap">'+h+'</span>':h}).join(' ')}
$$('[data-split]').forEach(function(e){var hero=!!e.closest('.sl');words(e,hero);if(!hero){e.classList.add('rv0');so.observe(e)}});
/* scrub text */
$$('.scrub').forEach(function(el){var w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),n=[],x;while(x=w.nextNode())n.push(x);n.forEach(function(t){var f=document.createDocumentFragment();t.textContent.split(/(\s+)/).forEach(function(p){if(!p)return;if(/^\s+$/.test(p)){f.appendChild(document.createTextNode(p))}else{var s=document.createElement('span');s.className='sw';s.textContent=p;f.appendChild(s)}});t.parentNode.replaceChild(f,t)})});
function scrub(){$$('.scrub').forEach(function(el){var r=el.getBoundingClientRect(),p=(innerHeight*.85-r.top)/(r.height+innerHeight*.3);p=Math.max(0,Math.min(1,p));var s=$$('.sw',el),n=Math.round(p*s.length);s.forEach(function(x,k){x.classList.toggle('lit',k<n)});$$('.ic',el).forEach(function(x){x.style.opacity=p>.05?1:.3})})}
/* parallax */
function par(){$$('.par img').forEach(function(im){var r=im.parentNode.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;var p=(r.top+r.height/2-innerHeight/2)/innerHeight;im.style.transform='translateY('+(p*-36)+'px)'}) }
addEventListener('scroll',function(){scrub();par()},{passive:true});scrub();par();
/* trust slider */
var ts=$$('.ts'),ti=0,tt;function tgo(n){if(!ts.length)return;ts[ti].classList.remove('on');ti=(n+ts.length)%ts.length;ts[ti].classList.add('on')}
$$('.tn button').forEach(function(b,k){b.onclick=function(){tgo(ti+(k?1:-1));clearInterval(tt);tt=setInterval(function(){tgo(ti+1)},7000)}});if(ts.length)tt=setInterval(function(){tgo(ti+1)},7000);
/* tilt magnético en botones */
$$('.btn').forEach(function(b){b.addEventListener('mousemove',function(e){var r=b.getBoundingClientRect();b.style.transform='translate('+((e.clientX-r.left-r.width/2)*.12)+'px,'+((e.clientY-r.top-r.height/2)*.2)+'px)'});b.addEventListener('mouseleave',function(){b.style.transform=''})});

$$('.rx').forEach(function(e){io.observe(e)});
var t3=$('.t3d .trust');
function d3(){if(!t3)return;if(innerWidth<700){t3.style.transform='';t3.style.opacity='';return}var r=t3.parentNode.getBoundingClientRect(),p=1-(r.top-innerHeight*.05)/(innerHeight*.95);p=Math.max(0,Math.min(1,p));var e=1-Math.pow(1-p,3),k=1-e;t3.style.transform='rotateX('+(k*38)+'deg) rotateY('+(k*-32)+'deg) scale('+(.42+.58*e)+')';t3.style.borderRadius=(24+k*36)+'px';t3.style.opacity=.35+.65*e}
addEventListener('scroll',d3,{passive:true});d3();

/* filtro del blog */
var bg2=$('#bgrid');if(bg2){var bc='all',bq='',cards=$$('.bc',bg2);function bf(){var n=0;cards.forEach(function(c){var ok=(bc==='all'||c.dataset.cat===bc)&&(!bq||c.dataset.t.indexOf(bq)>-1);c.style.display=ok?'':'none';if(ok){n++;c.classList.remove('pin');void c.offsetWidth;c.classList.add('pin')}});$('#bn').textContent=n;$('#be').hidden=n>0;var ft=$('#bfeat');if(ft)ft.style.display=(bc==='all'&&!bq)?'':'none'}
$$('[data-bc]').forEach(function(b){b.onclick=function(){$$('[data-bc]').forEach(function(x){x.classList.remove('on')});b.classList.add('on');bc=b.dataset.bc;bf()}});$('#bq').addEventListener('input',function(e){bq=e.target.value.toLowerCase().trim();bf()})}
draw();
var it=new URLSearchParams(location.search).get('items'),ta=$('textarea[name=msg]');if(it&&ta)ta.value='I would like a quote for: '+it+'.\n';
})();
/* linea de tiempo: progreso ligado al scroll */
(function(){var tl=document.querySelector('.tl');if(!tl)return;var st=[].slice.call(tl.querySelectorAll('.tstep'));function u(){var r=tl.getBoundingClientRect(),h=innerHeight,s0=h*.88,e0=h/2-r.height/2+40,p=(s0-r.top)/(s0-e0);p=Math.max(0,Math.min(1,p));tl.style.setProperty('--p',p);st.forEach(function(s,k){s.classList.toggle('on',p>=k/(st.length-1)-.04&&r.top<h*.9)})}
addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u()})();

(function(){
document.querySelectorAll('.fp-code').forEach(function(c){var b=c.querySelector('button')||c.insertBefore(document.createElement('button'),c.firstChild);b.type='button';b.textContent='Copy';b.addEventListener('click',function(){navigator.clipboard.writeText(c.querySelector('code').textContent).then(function(){b.textContent='Copied';setTimeout(function(){b.textContent='Copy'},1500)}).catch(function(){b.textContent='Select it'})})});
document.querySelectorAll('a.fp-video').forEach(function(a){a.addEventListener('click',function(e){var m=a.href.match(/youtu\.be\/([\w-]+)/);if(!m||e.ctrlKey||e.metaKey)return;e.preventDefault();var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+m[1]+'?autoplay=1';f.title=a.getAttribute('aria-label')||'YouTube video';f.allow='autoplay; fullscreen; encrypted-media';f.allowFullscreen=true;var d=document.createElement('div');d.className='fp-video';d.appendChild(f);a.replaceWith(d)})});
var body=document.querySelector('.post .body');if(!body)return;
var m=document.querySelector('.mins');if(m)m.textContent=' · '+Math.max(1,Math.round(body.textContent.trim().split(/\s+/).length/200))+' min read';
var hs=body.querySelectorAll('h2'),toc=document.querySelector('.toc');
if(toc&&hs.length>3){var d=document.createElement('div'),s=document.createElement('strong');s.textContent='On this page';d.appendChild(s);
hs.forEach(function(h,i){h.id=h.id||'s'+(i+1);var a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent;d.appendChild(a)});toc.appendChild(d)}
var more=document.querySelector('.more'),tag=document.querySelector('.phead .tag');
if(more&&tag&&window.fetch)fetch('/feeds/posts/summary/-/'+encodeURIComponent(tag.textContent.trim())+'?alt=json&max-results=4').then(function(r){return r.json()}).then(function(j){
var g=more.querySelector('.grid'),n=0;(j.feed.entry||[]).forEach(function(e){var l=e.link.filter(function(x){return x.rel=='alternate'})[0];
if(!l||n>2||l.href.split('/').pop()==location.pathname.split('/').pop())return;n++;
var c=document.createElement('article'),b=document.createElement('div'),h=document.createElement('h3'),a=document.createElement('a');c.className='card';a.href=l.href;a.textContent=e.title.$t;h.appendChild(a);
if(e.media$thumbnail){var ia=document.createElement('a'),im=document.createElement('img');ia.href=l.href;im.alt='';im.src=e.media$thumbnail.url.replace(/\/s72[^\/]*\//,'/w640-h360-c/').replace(/=s72[^&]*$/,'=w640-h360-c');ia.appendChild(im);c.appendChild(ia)}
b.appendChild(h);c.appendChild(b);g.appendChild(c)});if(n)more.hidden=false}).catch(function(){});
})();

// Scripts for the home page only.

// The menu on small screens
(function(){
  var top=document.querySelector('.top'), b=top&&top.querySelector('.menu'); if(!b) return;
  function set(open){top.classList.toggle('open',open);b.setAttribute('aria-expanded',open);}
  b.addEventListener('click',function(){set(!top.classList.contains('open'))});
  top.querySelector('nav').addEventListener('click',function(e){if(e.target.closest('a')) set(false)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape') set(false)});
})();


// The hero picture: an endless list of your systems. The second row is always the one being worked on; when it is
// done the list moves up a row, the finished one leaves at the top and a new one comes in at the bottom.
(function(){
  var box=document.querySelector('.kept'); if(!box) return;
  var ul=box.querySelector('ul'), n=ul.children.length;
  var items=[["Spring Boot","Version update","3.4","3.5"],["PostgreSQL","Infrastructure update","16","17"],["Supplier API","API maintenance","v2","v3"],["OpenSSL","Security fix","1 vulnerability","Patched"],["Invoice export","Bug fix","Times out","Fixed"],["Order email","Small improvement","Field requested","Live"],["Java","Version update","17","21"],["Kubernetes","Infrastructure update","1.31","1.33"],["Bank API","API maintenance","Certificate expiring","Renewed"],["Log4j","Security fix","1 vulnerability","Patched"],["Credit notes","Bug fix","Rounding error","Fixed"],["Sales report","Small improvement","Requested","Live"],[".NET","Version update","8","10"],["Redis","Infrastructure update","7.2","8.0"],["Payment gateway","API maintenance","Old endpoint","Migrated"],["Admin login","Security fix","Weak session","Hardened"],["Stock sync","Bug fix","Duplicates","Fixed"],["Delivery note","Small improvement","Column requested","Live"],["Angular","Version update","18","20"],["Docker base image","Infrastructure update","Outdated","Current"],["Tax authority API","API maintenance","Schema change","Adapted"],["jQuery","Security fix","2 vulnerabilities","Patched"],["PDF invoices","Bug fix","Wrong totals","Fixed"],["Price rule","Small improvement","Change requested","Live"],["PHP","Version update","8.2","8.4"],["TLS certificate","Infrastructure update","Expires in 9 days","Renewed"],["Carrier API","API maintenance","v1 retiring","On v2"],["Password reset","Security fix","Token reuse","Fixed"],["Nightly import","Bug fix","Fails on Sundays","Fixed"],["Customer export","Small improvement","CSV requested","Live"],["Hibernate","Version update","6.4","6.6"],["Oracle Database","Infrastructure update","19c","23ai"]];
  ul.firstElementChild.className='ok';
  if(matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  function add(){var d=items[n++%items.length], li=ul.firstElementChild.cloneNode(true), t=li.querySelectorAll('.roll span');
    li.className='';li.children[1].firstChild.textContent=d[0];li.querySelector('small').textContent=d[1];t[0].textContent=d[2];t[1].textContent=d[3];ul.appendChild(li)}
  function run(){
    var li=ul.children[1]; li.className='busy';
    setTimeout(function(){li.className='ok';ul.children[2].className='busy'; // the highlight passes straight to the next one, so one is always lit
      setTimeout(function(){ul.classList.add('move');
        setTimeout(function(){ul.classList.remove('move');ul.removeChild(ul.firstElementChild);add();run()},570);
      },260);
    },800);
  }
  run();
})();

// Fields of the "o" from the wordmark: the band at the very bottom of every page and the backdrop of a subpage opening.
// At random, one closes into an orange dot and later opens again.
[].forEach.call(document.querySelectorAll('.ticker,.ofield'),function(cv){
  if(!cv.getContext||!window.Path2D) return;
  var light=cv.className==='ofield', R=light?21:242, G=light?24:241, B=light?28:238, A=light?.17:.32; // ink on the light page, off-white on the dark footer
  // the o exactly as drawn in assets/spool-wordmark.svg; its centre is 449.277, 153.412 and it is 84 units from centre to edge
  var O=new Path2D('M449.277 235.919C433.807 235.919 419.626 232.266 406.735 224.961C393.843 217.656 383.691 207.718 376.278 195.149C368.865 182.579 365.159 168.667 365.159 153.412C365.159 137.942 368.865 123.976 376.278 111.514C383.691 99.0515 393.843 89.1678 406.735 81.8625C419.626 74.5572 433.807 70.9045 449.277 70.9045C464.962 70.9045 479.197 74.5572 491.981 81.8625C504.765 89.1678 514.864 99.0515 522.277 111.514C529.69 123.976 533.396 137.942 533.396 153.412C533.396 168.667 529.69 182.579 522.277 195.149C514.864 207.718 504.765 217.656 491.981 224.961C479.197 232.266 464.962 235.919 449.277 235.919ZM449.277 198.21C457.442 198.21 464.855 196.223 471.516 192.248C478.176 188.273 483.494 182.902 487.469 176.133C491.444 169.365 493.432 161.791 493.432 153.412C493.432 144.817 491.444 137.19 487.469 130.529C483.494 123.868 478.176 118.55 471.516 114.575C464.855 110.6 457.442 108.613 449.277 108.613C441.112 108.613 433.7 110.6 427.039 114.575C420.378 118.55 415.06 123.922 411.086 130.69C407.111 137.458 405.123 145.032 405.123 153.412C405.123 161.576 407.111 169.097 411.086 175.972C415.06 182.848 420.378 188.273 427.039 192.248C433.7 196.223 441.112 198.21 449.277 198.21Z');
  var ctx=cv.getContext('2d'), d, w, h, p, nx, ny, cells=[], on=false, raf, last, mx=null, my=null;
  function size(){d=window.devicePixelRatio||1;w=cv.clientWidth;h=cv.clientHeight;cv.width=w*d;cv.height=h*d;
    ny=Math.max(4,Math.round(h/(w<700?17:21)));p=h/ny;nx=Math.ceil(w/p)+1;
    cells=[];for(var i=0;i<nx*ny;i++){var a=Math.random()<.15?1:0;cells.push({v:a,to:a})}draw()}
  function draw(){
    ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,cv.width,cv.height);
    var ox=(w-nx*p)/2;
    for(var x=0;x<nx;x++)for(var y=0;y<ny;y++){
      var c=cells[x*ny+y], e=c.v*c.v*(3-2*c.v), k=p*(.23-.08*e)/84*d; // e runs from 0 (an open o) to 1 (a dot); it shrinks as the hole fills
      ctx.setTransform(k,0,0,k,(ox+x*p+p/2)*d-449.277*k,(y*p+p/2)*d-153.412*k);
      // as it closes, the o turns from its resting colour into the orange accent (255,90,31)
      ctx.fillStyle='rgb('+Math.round(R+(255-R)*e)+','+Math.round(G+(90-G)*e)+','+Math.round(B+(31-B)*e)+')';
      ctx.globalAlpha=A+(1-A)*e;ctx.fill(O,'evenodd');
      if(e>0){ctx.beginPath();ctx.arc(449.277,153.412,47*e,0,7);ctx.fill()}
    }
  }
  function tick(now){if(!on)return;var dt=Math.min(now-last,100)/1000;last=now;
    for(var i=0;i<cells.length;i++){var c=cells[i];
      // under the cursor they close at once and stay closed; they open again on their own after it moves on
      if(mx!==null){var hx=(w-nx*p)/2+Math.floor(i/ny)*p+p/2-mx, hy=(i%ny)*p+p/2-my;
        if(hx*hx+hy*hy<p*p*4.4){c.to=1;c.v=Math.min(1,c.v+dt*14);continue}}
      if(c.v===c.to){if(Math.random()<dt*(c.to?.3:.055))c.to=1-c.to} // on its own, each one closes now and then and opens again after a few seconds, so about one in six is a dot
      else c.v=c.to?Math.min(1,c.v+dt*1.5):Math.max(0,c.v-dt*1.5)}
    draw();raf=requestAnimationFrame(tick)}
  function run(go){if(go===on)return;on=go;cancelAnimationFrame(raf);if(go){last=performance.now();raf=requestAnimationFrame(tick)}}
  size(); window.addEventListener('resize',size);
  if(matchMedia('(prefers-reduced-motion:reduce)').matches||!window.IntersectionObserver) return;
  new IntersectionObserver(function(e){run(e[0].isIntersecting)}).observe(cv);
  if(light) return;
  cv.addEventListener('pointermove',function(e){var r=cv.getBoundingClientRect();mx=e.clientX-r.left;my=e.clientY-r.top});
  cv.addEventListener('pointerleave',function(){mx=null});
});

// The short quiz before the call: three clicks (or skip), then an email with the answers already filled in.
(function(){
  var box=document.querySelector('[data-quiz]'); if(!box) return;
  var Q=[
    {k:'Maintained by',q:'Who maintains your custom software today?',a:['An outside vendor','Our own developers','A mix of both','Nobody, really']},
    {k:'Systems',q:'How many systems are we talking about?',a:['One','Two to five','More than five','Not sure yet']},
    {k:'Biggest problem',q:'What bothers you most about it?',a:['It costs too much','Changes take too long','We depend on one vendor or person','Updates and security fall behind'],other:'Or say it in your own words'}
  ];
  var ans=[], busy=false, still=matchMedia('(prefers-reduced-motion:reduce)').matches;
  function el(tag,cls,text){var e=document.createElement(tag);if(cls)e.className=cls;if(text!=null)e.textContent=text;return e;}
  function link(text,fn){var b=el('button','quiz-back',text);b.type='button';b.addEventListener('click',fn);return b;}
  // Build one screen: k is the question number, Q.length is the last page.
  function screen(k,live){
    var f=document.createDocumentFragment(), last=k>=Q.length;
    var t=el('div','quiz-top');
    var m=el('div','quiz-meter');Q.forEach(function(q,i){m.appendChild(el('i',i<=k?'on':null))});t.appendChild(m);
    t.appendChild(el('span',null,last?'Ready':(k+1)+' of '+Q.length));f.appendChild(t);
    var body=el('div','quiz-body');
    if(!last){
      body.appendChild(el('h3',null,Q[k].q));
      var o=el('div','quiz-opts');
      Q[k].a.forEach(function(a,i){var b=el('button',ans[k]===a?'picked':null,a);b.type='button';b.style.setProperty('--i',i);
        if(live)b.addEventListener('click',function(){if(busy)return;ans[k]=a;[].forEach.call(o.children,function(x){x.classList.remove('picked')});b.classList.add('picked');go(k+1,1,180)});o.appendChild(b)});
      body.appendChild(o);
      if(Q[k].other){ // a free-text answer for the last question
        var form=el('form','quiz-other'), inp=el('input'), ok=el('button','btn','Next');
        inp.type='text';inp.maxLength=160;inp.placeholder=Q[k].other;inp.setAttribute('aria-label',Q[k].other);
        if(ans[k]&&Q[k].a.indexOf(ans[k])<0)inp.value=ans[k];
        ok.type='submit';form.appendChild(inp);form.appendChild(ok);
        if(live)form.addEventListener('submit',function(e){e.preventDefault();var v=inp.value.trim();if(!v){inp.focus();return;}if(busy)return;ans[k]=v;go(k+1,1)});
        body.appendChild(form);
      }
    }else{
      var some=ans.some(function(x){return x});
      body.appendChild(el('h3',null,some?'Thanks. That is enough to start the call in the right place.':'No problem. We can go through it on the call.'));
      var ul=el('ul','quiz-sum');
      Q.forEach(function(q,i){var li=el('li',ans[i]?null:'none');li.appendChild(el('span',null,q.k));var v=el('b',null,ans[i]||'Not answered');v.title=ans[i]||'';li.appendChild(v);ul.appendChild(li)});
      body.appendChild(ul);
    }
    f.appendChild(body);
    var foot=el('div','quiz-foot');
    if(!last){
      var bk=link('Back',function(){go(k-1,-1)}); if(!k)bk.style.visibility='hidden'; foot.appendChild(bk);
      foot.appendChild(link('Skip the questions',function(){go(Q.length,1)}));
    }else{
      var lines=Q.map(function(q,i){return ans[i]?q.k+': '+ans[i]:null}).filter(Boolean);
      var a=el('a','btn','Book a 30-minute call');
      a.href='https://cal.com/pekka/spool'+(lines.length?'?notes='+encodeURIComponent(lines.join('\n')):'');a.target='_blank';a.rel='noopener';
      foot.appendChild(a);foot.appendChild(link(ans.some(function(x){return x})?'Change an answer':'Answer the questions',function(){ans=[];go(0,-1)}));
      foot.classList.add('end');
    }
    f.appendChild(foot);return f;
  }
  // dir: 1 forward, -1 back, 0 no animation (first paint, resize)
  function paint(k,dir){box.textContent='';box.appendChild(screen(k,true));box.classList.remove('out','show');
    if(!dir)return;
    if(dir>0&&k<Q.length)box.querySelectorAll('.quiz-meter i')[k].classList.add('new');
    void box.offsetWidth;box.classList.add('show');}
  function go(k,dir,wait){
    if(busy)return;busy=true;
    setTimeout(function(){box.style.setProperty('--d',dir);box.classList.remove('show');box.classList.add('out');
      setTimeout(function(){paint(k,dir);busy=false;},still?0:170);},wait||0);
  }
  // one fixed height: as tall as the tallest screen at this width
  function size(){
    var keep=ans.slice(), max=0; box.style.minHeight='';
    for(var k=0;k<=Q.length;k++){ans=k===Q.length?Q.map(function(q){return q.a.reduce(function(a,b){return b.length>a.length?b:a})}):keep;box.textContent='';box.appendChild(screen(k,false));max=Math.max(max,box.offsetHeight);}
    ans=keep;box.style.minHeight=max+'px';
  }
  var cur=0; box.classList.add('on');
  var _paint=paint; paint=function(k,dir){cur=k;_paint(k,dir)};
  size();paint(0,0);
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(function(){size();_paint(cur,0)});
  var rt;window.addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){size();_paint(cur,0)},200)});
})();

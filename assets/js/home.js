/* DevOps terminal + API hub + API log. All values are illustrative. */
(function(){
  var still=matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Terminal */
  var term=document.getElementById('term');
  var lines=[
    ['$ git push origin main','dim'],
    ['\u2713 build passed in 38s','ok'],
    ['\u2713 214 tests passed','ok'],
    ['\u2192 deploying to production','dim'],
    ['\u2713 live \u00b7 v2.4.1 \u00b7 0 errors','ok']
  ];
  function row(l){var d=document.createElement('div');d.className=l[1];d.textContent=l[0];return d;}
  if(still){lines.forEach(function(l){term.appendChild(row(l));});}
  else{
    var li=0;
    (function next(){
      if(li===0)term.textContent='';
      var l=lines[li],full=l[0],i=0,d=document.createElement('div');
      d.className=l[1];term.appendChild(d);
      var caret=document.createElement('span');caret.className='caret';
      (function type(){
        d.textContent=full.slice(0,i);d.appendChild(caret);
        if(i++<full.length){setTimeout(type,l[1]==='dim'?38:20);}
        else{
          caret.remove();li=(li+1)%lines.length;
          setTimeout(next,li===0?3200:900);
        }
      })();
    })();
  }

  /* API log */
  var log=document.getElementById('apilog');
  var calls=[['GET','/v1/orders'],['POST','/v1/quotes'],['GET','/v1/customers'],['PUT','/v1/inventory/42'],['POST','/webhooks/payments'],['GET','/v1/reports/daily'],['POST','/auth/token']];
  var codes=['200','200','201','204'];
  function addCall(){
    var c=calls[Math.floor(Math.random()*calls.length)];
    var ms=12+Math.floor(Math.random()*70);
    var code=c[0]==='POST'?'201':(c[0]==='PUT'?'204':'200');
    var d=document.createElement('div');
    var b=document.createElement('b');b.textContent=c[0]+' ';
    var p=document.createTextNode(c[1]+'  ');
    var s=document.createElement('span');s.textContent=code+' \u00b7 '+ms+' ms';
    d.appendChild(b);d.appendChild(p);d.appendChild(s);
    log.appendChild(d);
    while(log.children.length>4)log.removeChild(log.firstChild);
  }
  for(var k=0;k<4;k++)addCall();
  if(!still)setInterval(addCall,1400);

  /* Hub */
  var cv=document.getElementById('hub'),g=cv.getContext('2d');
  var names=['CRM','ERP','Payments','Cloud','Data','Auth','Email','Analytics'];
  var W,H,dpr,nodes=[],packets=[],rings=[],visible=true,last=0,spawnAt=0;
  function layout(){
    dpr=Math.min(window.devicePixelRatio||1,2);
    W=cv.clientWidth;H=cv.clientHeight;
    cv.width=W*dpr;cv.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0);
    var cx=W/2,cy=H/2,rx=W*.36,ry=H*.36;
    nodes=names.map(function(n,i){
      var a=Math.PI*2*i/names.length-Math.PI/2;
      return {n:n,x:cx+Math.cos(a)*rx,y:cy+Math.sin(a)*ry};
    });
    g.font='500 12px Onest, system-ui, sans-serif';
    nodes.forEach(function(n){n.w=g.measureText(n.n).width+24;});
    if(still)draw(0);
  }
  function rr(x,y,w,h,r){g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath();}
  function mark(cx,cy){
    var k=.9,ox=cx-18,oy=cy-18,gr=g.createLinearGradient(ox,oy,ox+36,oy+36);
    gr.addColorStop(0,'#ffb347');gr.addColorStop(.55,'#ff5fa2');gr.addColorStop(1,'#8b6dff');
    rr(ox,oy,36,36,10);g.fillStyle=gr;g.fill();
    g.strokeStyle='#0a0a10';g.lineWidth=3.6;g.lineCap='round';g.lineJoin='round';
    g.beginPath();g.moveTo(ox+14*k,oy+9*k);g.lineTo(ox+14*k,oy+31*k);g.stroke();
    g.beginPath();g.moveTo(ox+28*k,oy+9*k);g.lineTo(ox+14.5*k,oy+21.5*k);g.lineTo(ox+28*k,oy+31*k);g.stroke();
  }
  function draw(t){
    var cx=W/2,cy=H/2;
    g.clearRect(0,0,W,H);
    nodes.forEach(function(n){
      g.strokeStyle='rgba(255,255,255,.12)';g.lineWidth=1;
      g.beginPath();g.moveTo(cx,cy);g.lineTo(n.x,n.y);g.stroke();
    });
    rings.forEach(function(r){
      g.strokeStyle='rgba(255,164,59,'+(.5*(1-r.p)).toFixed(3)+')';g.lineWidth=1.5;
      g.beginPath();g.arc(cx,cy,34+r.p*70,0,6.2832);g.stroke();
    });
    packets.forEach(function(p){
      var n=nodes[p.i];
      for(var j=0;j<5;j++){
        var q=Math.max(0,Math.min(1,p.dir>0?p.p-j*.03:p.p+j*.03));
        var x=p.dir>0?cx+(n.x-cx)*q:n.x+(cx-n.x)*q;
        var y=p.dir>0?cy+(n.y-cy)*q:n.y+(cy-n.y)*q;
        g.fillStyle=(p.c==0?'rgba(255,164,59,':'rgba(255,95,162,')+(1-j*.2).toFixed(2)+')';
        g.beginPath();g.arc(x,y,3.2-j*.4,0,6.2832);g.fill();
      }
    });
    nodes.forEach(function(n){
      rr(n.x-n.w/2,n.y-14,n.w,28,14);
      g.fillStyle='#0a0a10';g.fill();
      g.strokeStyle='rgba(255,255,255,.22)';g.stroke();
      g.fillStyle='#d6d7e6';g.font='500 12px Onest, system-ui, sans-serif';
      g.textAlign='center';g.textBaseline='middle';g.fillText(n.n,n.x,n.y+.5);
    });
    g.beginPath();g.arc(cx,cy,34,0,6.2832);g.fillStyle='#0a0a10';g.fill();
    g.strokeStyle='rgba(255,164,59,.75)';g.lineWidth=1.5;g.stroke();
    mark(cx,cy);
  }
  function loop(t){
    if(visible){
      var dt=Math.min(.05,(t-last)/1000||0);last=t;
      if(t>spawnAt){
        packets.push({i:Math.floor(Math.random()*nodes.length),p:0,dir:Math.random()<.5?1:-1,c:Math.random()<.6?0:1,v:.35+Math.random()*.3});
        spawnAt=t+260;
      }
      packets.forEach(function(p){p.p+=p.v*dt;});
      packets=packets.filter(function(p){return p.p<1.1;});
      rings.forEach(function(r){r.p+=dt/2.6;});
      rings=rings.filter(function(r){return r.p<1;});
      if(!rings.length||rings[rings.length-1].p>.5)rings.push({p:0});
      draw(t);
    }
    requestAnimationFrame(loop);
  }
  addEventListener('resize',layout);
  if('IntersectionObserver' in window){new IntersectionObserver(function(e){visible=e[0].isIntersecting;}).observe(cv);}
  layout();
  if(!still)requestAnimationFrame(loop);
})();

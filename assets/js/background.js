(function(){
  var c=document.getElementById('dots'),g=c.getContext('2d');
  var W,H,dpr,gap=32,mx=-9999,my=-9999,tx=-9999,ty=-9999;
  var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function size(){
    dpr=Math.min(window.devicePixelRatio||1,2);W=innerWidth;H=innerHeight;
    c.width=W*dpr;c.height=H*dpr;g.setTransform(dpr,0,0,dpr,0,0);
    if(still)frame(0);
  }
  function frame(t){
    mx+=(tx-mx)*.14;my+=(ty-my)*.14;
    g.clearRect(0,0,W,H);
    var R=160;
    for(var y=gap/2;y<H+gap;y+=gap){
      for(var x=gap/2;x<W+gap;x+=gap){
        var v=Math.sin(x*.009+t*.0006)+Math.sin(y*.012-t*.0008)+Math.sin((x+y)*.006+t*.0004);
        var n=(v+3)/6,r=.6+n*1.2,a=.08+n*.3;
        var dx=x-mx,dy=y-my,d=Math.sqrt(dx*dx+dy*dy);
        if(d<R){
          var k=1-d/R;k*=k;
          r+=k*2.8;a=Math.min(.95,a+k*.65);
          g.fillStyle='rgba(255,164,59,'+a.toFixed(3)+')';
        }else{
          g.fillStyle='rgba(170,182,255,'+a.toFixed(3)+')';
        }
        g.beginPath();g.arc(x,y,r,0,6.2832);g.fill();
      }
    }
    if(!still)requestAnimationFrame(frame);
  }
  addEventListener('resize',size);
  addEventListener('pointermove',function(e){tx=e.clientX;ty=e.clientY;if(mx<-999){mx=tx;my=ty;}},{passive:true});
  size();
  if(!still)requestAnimationFrame(frame);
})();

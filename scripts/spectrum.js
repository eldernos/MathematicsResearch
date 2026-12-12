'use strict';
// One unit is 1/60. All displayed endpoints and labels are exact.
function section(a,b) {
  const lo = Math.max(0,a+b-60), hi = 60-Math.abs(a-b);
  const vertices = [[0,0],[0,60-a],[a,60],[60,a],[60-a,0]];
  return {lo,hi,vertices:[...new Set(vertices.map(([x,y])=>[76+5*x,320-5*y].join(',')))]};
}
function fraction(x) {
  let a=x,b=60;
  while(b) [a,b]=[b,a%b];
  return a===60 ? String(x/a) : x/a+'/'+60/a;
}
if (typeof document !== 'undefined') {
  const get=id=>document.getElementById(id);
  const presets = document.querySelectorAll('[data-pair]');
  function draw() {
    const a=Number(get('first').value),b=Number(get('second').value);
    const {lo,hi,vertices}=section(a,b);
    get('region').setAttribute('points',vertices.join(' '));
    for (const [id,attr] of [['first',a],['second',b]]) {
      get(id+'-value').value=fraction(attr);
      get(id).setAttribute('aria-valuetext',fraction(attr));
    }
    for (const id of ['lo','hi']) {
      const x=76+5*b,y=320-5*(id==='lo'?lo:hi);
      get(id).setAttribute('cx',x);
      get(id).setAttribute('cy',y);
      const n=id==='lo'?'1':'2';
      get('allowed').setAttribute('x'+n,x);
      get('allowed').setAttribute('y'+n,y);
    }
    get('limits').textContent='a = '+fraction(a)+',  b = '+fraction(b)+'   →   c '+(lo===hi?'= '+fraction(lo):'∈ ['+fraction(lo)+', '+fraction(hi)+']');
    presets.forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.pair===a+','+b)));
  }
  presets.forEach(button=>button.addEventListener('click',()=>{
    [get('first').value,get('second').value]=button.dataset.pair.split(',');
    draw();
  }));
  for (const id of ['first','second']) get(id).addEventListener('input',draw);
  draw();
  get('adjust').hidden=false;
}

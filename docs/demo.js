
const art=document.querySelector('.art'),scene=art.firstElementChild, motion=matchMedia('(prefers-reduced-motion: reduce)')
art.addEventListener('pointermove',e=>{
 if(e.pointerType==='touch'||motion.matches)return
 const b=art.getBoundingClientRect()
 scene.style.setProperty('--rx',(0.5-(e.clientY-b.top)/b.height)*16+'deg')
 scene.style.setProperty('--ry',((e.clientX-b.left)/b.width-0.5)*24+'deg')
})
art.onpointerleave=()=>scene.removeAttribute('style')
const samples=[
['Find the latest invoice from Atlas in Mail.','Open Mail and focus Search.','Search for “Atlas invoice”.','Show the newest match for review.'],
['Rename the selected deck to Athens Brief.','Check the selection in Finder.','Preview “Athens Brief.key”.','Check for an existing file with that name.'],
['Show me how to export this as a PDF.','Find the File menu in the current app.','Point to Export as PDF if available.','Wait for you to click.']
]
const buttons=[...document.querySelectorAll('.tabbar button')]
function select(i){
 buttons.forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j)))
 document.getElementById('quote').textContent='“'+samples[i][0]+'”'
 document.getElementById('steps').replaceChildren(...samples[i].slice(1).map(s=>{const l=document.createElement('li');l.textContent=s;return l}))
 document.querySelector('.wave').replaceChildren(...Array.from({length:58},(_,j)=>{const l=document.createElement('i');l.style.setProperty('--h',5+Math.abs(Math.sin(j*.38+i)*Math.cos(j*2.7))*38+'px');l.style.setProperty('--delay',-j*.09+'s');return l}))
}
buttons.forEach((b,i)=>b.onclick=()=>select(i));select(0)

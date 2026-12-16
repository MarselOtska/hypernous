const art = document.querySelector('.art')
const scene = art.querySelector('.scene')
const motion = matchMedia('(prefers-reduced-motion: reduce)')
let touchId = null

function tilt(e) {
  const box = art.getBoundingClientRect()
  const fraction = (value, size) => Math.max(0, Math.min(1, value / size)) - 0.5
  const x = fraction(e.clientX - box.left, box.width)
  const y = fraction(e.clientY - box.top, box.height)
  scene.style.setProperty('--rx', -y * 16 + 'deg')
  scene.style.setProperty('--ry', x * (e.pointerType === 'touch' ? 42 : 24) + 'deg')
}

function center() {
  touchId = null
  art.classList.remove('dragging')
  scene.style.removeProperty('--rx')
  scene.style.removeProperty('--ry')
}

art.addEventListener('pointerdown', e => {
  if (motion.matches || e.pointerType !== 'touch' || !e.isPrimary) return
  touchId = e.pointerId
  art.setPointerCapture(touchId)
  art.classList.add('dragging')
  tilt(e)
})
art.addEventListener('pointermove', e => {
  if (motion.matches || !e.isPrimary) return
  if (e.pointerType === 'touch' ? e.pointerId !== touchId : touchId !== null) return
  tilt(e)
})
for (const event of ['pointerup', 'pointercancel', 'lostpointercapture']) {
  art.addEventListener(event, e => {
    if (e.pointerId === touchId) center()
  })
}
art.addEventListener('pointerleave', () => {
  if (touchId === null) center()
})
motion.addEventListener('change', center)
window.addEventListener('blur', center)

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

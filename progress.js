const storageKey='saokids2'
const fresh=()=>({version:3,island:false,stepsByLesson:Array(12).fill(0),age:0,i:0,step:0,done:[],started:false})
let state=fresh(), guest=false, warning='', canSave=true
const valid=(n,max)=>Number.isInteger(n)&&n>=0&&n<max
function save(){
  if(guest||presenting||!canSave)return
  try{localStorage.setItem(storageKey,JSON.stringify(state))}
  catch{temporary()}
}
function temporary(){
  canSave=false
  warning='Không lưu được trên máy này. Em vẫn học được đến khi tải lại hoặc đóng trang.'
  const note=document.querySelector('#notice')
  if(note)note.textContent=warning
}
function readProgress(){
  let raw,legacy
  try{
    raw=localStorage.getItem(storageKey)
    if(raw===null)legacy=localStorage.getItem('saokids1')
  }catch{return temporary()}
  try{
    if(raw===null&&legacy==null)return
    const old=raw===null, obj=JSON.parse(old?legacy:raw)
    const list=old?obj:obj.done
    if(!Array.isArray(list))throw Error()
    const done=[...new Set(list.filter(n=>valid(n,12)))]
    if(old){
      const next=data.findIndex((_,j)=>!done.includes(j))
      state={...fresh(),done,i:next<0?11:next,started:!!done.length}
    }else{
      if(![2,3].includes(obj.version)||!valid(obj.i,12)||!valid(obj.step,3)||!valid(obj.age,2)||typeof obj.started!=='boolean')throw Error()
      state={...fresh(),i:obj.i,age:obj.age,step:obj.step,started:obj.started,done}
      if(obj.version===3){
        state.island=obj.island===true
        const steps=obj.stepsByLesson
        if(!Array.isArray(steps)||steps.length!==12||!steps.every(n=>valid(n,3)))warning='Một số bước bị lỗi. Em vẫn còn các dấu đã lưu.'
        else state.stepsByLesson=steps.slice()
      }
      state.stepsByLesson[state.i]=state.step
    }
    if(list.length!==done.length)warning='Đã giữ các dấu hợp lệ và bỏ mục trùng hoặc sai.'
    if(old||warning||obj.version===2)save()
  }catch{warning='Không đọc được tiến độ cũ. Em có thể học lại và lưu tiến độ mới.'}
}
function move(i,step=presenting?0:state.stepsByLesson[i]){
  if(i===12)return render(presenting?'recap':'summary')
  if(!valid(i,12)||!valid(step,3))return
  const same=(page==="lesson"||presenting)&&state.i===i&&state.step!==step
  if(!presenting)state.stepsByLesson[i]=step
  Object.assign(state,{i,step,started:true})
  save()
  render(presenting?'show':'lesson',same&&!presenting?'current-step':null)
}
function mark(){
  const {i,done}=state
  state.done=done.includes(i)?done.filter(x=>x!==i):[...done,i]
  save()
  render('lesson','mark')
}
function shared(){
  guest=true
  state=fresh()
  render('home')
}
function reset(){
  if(!confirm('Xóa tiến độ tự đánh dấu và trở về buổi 1 trên trình duyệt này?'))return
  state=fresh()
  warning=''
  canSave=true
  save()
  render('home')
}

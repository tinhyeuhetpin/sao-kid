const $=s=>document.querySelector(s)
const btn=(label,action,k='',cls='',attr='')=>`<button class="${cls}" onclick="${action.replaceAll('"','&quot;')}" ${attr}>${icon(k)}${label}</button>`
const link=(path,label,open=false)=>single?'':`<a href="${path}" ${open?'target="_blank" rel="noopener"':'download'}>${icon(open?'doc':'download')}${label}</a>`
const num=i=>String(i+1).padStart(2,'0')
const group=()=>state.age?'Creator':'Explorer'
const stages=['Đảo máy tính','Thành phố ngôn từ','Vương quốc con số','Xưởng sáng tạo','Sân khấu tài năng']
const stage=i=>i===11?4:Math.floor(i/3)
const goPage=(text,p,k='',cls='')=>btn(text,`render('${p}')`,k,cls)
const mapBtn=()=>goPage('Xem lộ trình','map','map')
const labBtn=()=>goPage('Phòng luyện tập','lab','game')
const backHome=()=>goPage('Về trang đầu','home','back')
const robot=()=>$('#robot').innerHTML
const limit='Bản HTML rời dùng để học và luyện tập. Mở index.html trong bộ ZIP đã giải nén để dùng các tệp Office, PDF, ảnh và tài liệu gia đình.'
let presenting=false,page='home',whole=false
function ageSelect(){
 return `<select aria-label="Mức nhiệm vụ" onchange="state.age=this.selectedIndex;if(page==='pilot'){save();beginTrial();return}if(page==='teacher')state.i=document.getElementById('pick').selectedIndex;else save();render(page,'age')" id="age"><option>Explorer · 8–9 tuổi</option><option ${state.age?'selected':''}>Creator · 10–12 tuổi</option></select>`
}
function progress(){
 return `<div class="row"><b>Tiến độ của em</b><strong>${state.done.length}/12 buổi</strong></div><progress aria-label="Tiến độ tự đánh dấu" max="12" value="${state.done.length}"></progress>`
}
function home(){
 const {i,step,started}=state
 return `<section class="hero">
 <div><b class="tag">${icon('star')} Hội chợ tuổi thơ</b>
 <h1>Em làm chủ máy tính</h1><span>12 buổi cùng <strong>thầy Lương Mai Sao</strong></span></div>
 <div class="sky"><i>✦</i>${robot()}<i>✦</i></div></section>
 <div class="layout"><article class="card start">
 <div class="row"><b class="tag">${icon(symbols[i])} Buổi ${num(i)}</b> <b>${stages[stage(i)]}</b></div>
 <div class="preview"><div><h2>${data[i][0]}</h2><div>${icon('folder')} ${products[i]}</div></div>${i===0?picture():''}</div>
 <p class="first"><b>Bước ${step+1}</b> ${instruction(i,step)}</p>
 ${btn((started?'Tiếp tục':'Bắt đầu')+' buổi '+(i+1)+icon('next'),'move(state.i,state.step)','','primary launch')}
 </article><aside class="card tools">${progress()}<label>Mức nhiệm vụ ${ageSelect()}</label><div class="shortcuts">${mapBtn()}${btn('Khám phá đảo','chooseMode(true)','map')}${labBtn()}</div></aside></div>
 <div class="row bottom">${guest?btn('Rời phiên máy chung','location.reload()'):btn('Học trên máy chung · Không lưu','shared()','user','plain')}
 ${guest?'':btn('Đặt lại tiến độ','reset()','','plain')}</div>`
}
function listRoute(){
 return `<h1>Lộ trình của em</h1>${progress()}<div class="route">`+stages.map((name,k)=>`<section class="card"><b>Chặng ${k+1}</b><h2>${name}</h2>${data.map((r,j)=>stage(j)!==k?'':btn(`<span>${num(j)} · ${r[0]}<small>${j===state.i?'→ Đang chọn · ':''}${state.done.includes(j)?'✓ Đã đánh dấu':'○ Chưa đánh dấu'}</small></span>`,`move(${j})`,symbols[j],'stop',j===state.i?'aria-current="step"':'')).join('')}</section>`).join('')+'</div>'
}
function fileFor(i){
 const n=state.age?5:3
 return ['', 'Thu.txt','','Gioi-thieu.docx','Thiep.docx','Lich.docx',...Array(3).fill('Bang-gia-'+n+'.xlsx'),'Ke-chuyen-'+n+'.pptx','Ap-phich.pptx',''][i]
}
function instruction(i,s){
 if(i===5&&state.age&&s<2)return ['Trong Word chọn Chèn → Bảng. Tạo 3 cột và 5 hàng gồm một hàng tiêu đề và bốn ca.','Ghi Ca, Việc và Bạn. Dùng Tab sang ô kế. Điền bốn ca và dùng biệt danh.'][s]
 if(i===8&&s<2)return s?'Chọn A1 đến B'+(state.age?6:4)+'. Chọn Chèn → Biểu đồ cột → Cột nhóm.':'Mở trang Phieu. Nhập lượt chọn theo thứ tự '+votes.slice(0,state.age?5:3).join(', ')+'.'
 if(i===7||i===8)if(!s)return 'Mở lại Bang-gia.xlsx đã lưu. '+data[i][2]
 return data[i][s+2]
}
function stepCard(s){
 const {i}=state,j=embedded[i+'-'+s]
 return `<article class="card step"><div class="directions">
 <b class="tag">Bước ${s+1} / 3</b><h2 ${whole?'':'id="current-step" tabindex="-1"'}>${instruction(i,s)}</h2>
 <p class="correct">${icon('check')} ${checks[i][s]}</p>
 <details><summary>Gợi ý của Robot Sao</summary>${stepHints[i]?.[s]||data[i][5]}</details>
 ${j===undefined?'':`<div class="practice">${gameButton(j)}<div class="game"></div></div>`}</div>
 <div class="example"><b>Ví dụ mô phỏng</b><div>${example(i,s)}</div></div></article>`
}
function lesson(){
 const {i,step,done,age}=state,d=data[i],file=fileFor(i),again=i===7||i===8
 return `<div class="row toolbar">${presenting?goPage('Thoát trình chiếu','teacher','back')+'← → chuyển bước · Esc thoát':mapBtn()+ageSelect()+labBtn()}</div>
 <div class="row title"><div><b>Buổi ${num(i)} · ${stages[stage(i)]}</b><h1>${d[0]}</h1></div>${robot()}</div>
 ${taskIndex[i].pilot?btn("Thử nhiệm vụ · "+sites[i],"beginTrial()",symbols[i],"challengeLink"):""}
 <p class="question">${d[1]}</p>
 <div class="row"><strong>${icon('folder')} ${products[i]} · ${i<2?'Tam / ':''}${d[11]}</strong>
</div>
 <p class="task"><b>${group()}</b> · ${d[6+age]}${[6,8].includes(i)?" Xem dữ liệu ở trang The bai.":""}</p>
 ${whole?[0,1,2].map(stepCard).join(''):stepCard(step)}
<div class="row materials"> ${file&&!presenting&&!single?(again?'<details><summary>Mở lại bảng đã lưu từ buổi trước</summary>Chỉ tải nếu cần làm lại. Lưu với tên khác để giữ bài cũ. '+link('Tap/'+file,'Bản trống dự phòng')+'</details>':link('Tap/'+file,'Tải bài tập · '+file)):''} ${presenting?'':btn(whole?'Xem từng bước':'Xem toàn bài','whole=!whole;render(page)')}</div>
 ${whole?'':`<div class="row">${btn('Bước trước',`move(${i},${step-1})`,'back','',step?'':'disabled')}${step<2?btn('Bước tiếp'+icon('next'),`move(${i},${step+1})`,'','primary'):btn('Tự kiểm tra',"document.getElementById('review').focus()",'check','primary')}</div>`}
 <section class="card review"><h2 id="review" tabindex="-1">Em tự kiểm tra</h2>${d[8]}
 <details><summary>Đối chiếu đáp án mẫu</summary>${d[10]} ${file?link('Mau/'+file,'Tải mẫu '+file):''}</details>
 <p>Ở nhà · ${d[9]}</p>
 ${presenting?'':btn(done.includes(i)?'Bỏ dấu hoàn thành':'Em đã làm xong','mark()','check','primary','id="mark"')+'<p>Dấu của em chỉ để nhớ bài, không phải điểm hay chứng nhận. Web không đọc tệp trên máy.</p>'+progress()}</section>
 <div class="row">${btn('Bài trước',`move(${i-1})`,'back','',i?'':'disabled')}${presenting?'':btn('Làm lại buổi này','whole=false;move(state.i,0)')+mapBtn()}${btn((i===11?'Tổng kết':'Bài tiếp')+icon('next'),`move(${i+1})`,'','primary')}</div>`
}
function recap(){
 return `${goPage('Thoát trình chiếu','teacher','back')}<h1>Hội chợ tuổi thơ</h1><section class="card"><h2>Bốn sản phẩm của quầy</h2>${example(11,0)}<h2>Khách mua thêm một hộp sữa.</h2>Tệp nào cần sửa? Vì sao đơn giá trên áp phích vẫn giữ nguyên?</section>`
}
function summary(){
 const missing=data.map((d,i)=>state.done.includes(i)?'':btn(num(i)+' · '+d[0],`move(${i})`,symbols[i])).join('')
 return `<h1>Tổng kết hội chợ</h1><div class="card">${progress()}<h2>Bốn sản phẩm của em</h2>${example(11,0)}<h2>${missing?'Buổi chưa đánh dấu':'Đủ 12 dấu! Em muốn ôn bài nào?'}</h2><div class="actions">${missing||mapBtn()}</div>${backHome()}</div>`
}
function lab(){
 return backHome()+`<h1>Phòng luyện tập</h1>${ageSelect()}<section class="card practice"><div class="grid">${games.map((_,j)=>gameButton(j)).join('')}</div><div class="game"></div></section>`
}
function teacher(){
 return `<h1>Góc giáo viên</h1><section class="card"><h2>Trình chiếu từng bước</h2><div class="actions">${ageSelect()}<select aria-label="Buổi trình chiếu" id="pick">${data.map((d,j)=>`<option ${state.i===j?'selected':''}>${num(j)} · ${d[0]}</option>`).join('')}</select>
 ${btn('Trình chiếu',"startShow()",'slide','primary')}</div>
 <p>Dùng ← và → để chuyển bước. Nhấn Esc để thoát. Trình chiếu không ghi vào tiến độ học sinh.</p></section>
 ${single?limit:`<section class="card"><h2>Hồ sơ lớp học</h2>Chép riêng thư mục Tap cho mỗi em. Dùng dữ liệu giả định. Đánh giá qua quan sát và giữ riêng hồ sơ từng em.
 <div class="actions">${['Giao-an.docx','Giao-vien.pdf','Danh-gia.xlsx','Hoc-sinh.pdf','Ho-chieu.pdf','Chung-nhan.pdf','Robot-Sao.png'].map(f=>link(f,f)).join('')}</div>
 <h2>Slide và đáp án · ${group()}</h2>${data.map((d,j)=>`<details><summary>${num(j)} · ${d[0]}</summary>${d[10]}<div class="actions">${link('B'+num(j)+'.pptx','Slide '+num(j))}${fileFor(j)?link('Mau/'+fileFor(j),'Đáp án '+fileFor(j)):''}</div></details>`).join('')}</section>`}`
}
function parents(){
 return '<h1>Góc phụ huynh</h1><div class="parents">'+['Hoc-phi','Phu-huynh'].map((f,j)=>`<section class="card">${icon(j?'heart':'doc')}<h2>${j?'Đồng hành cùng con':'Trước đăng ký'}</h2><p>${j?'Theo dõi từng chặng và cùng con xem lại sản phẩm. Điền xong, hãy in ngay vì trang không tự lưu.':'Tìm hiểu học phí, thời lượng, dụng cụ và những điều cần thống nhất trước khi vào lớp.'}</p><div class="actions">${single?f+' · Xem trong bộ ZIP':link(f+'.html','Mở HTML',true)+link(f+'.pdf','Tải PDF')}</div></section>`).join('')+'</div>'
}
let previous
function startShow(){
 state={...state,i:$('#pick').selectedIndex,step:0}
 render('show')
}
function render(p,focus){
 useKey=null
 if((page==='teacher'||presenting)&&!['teacher','show','recap','pilotShow'].includes(p))state=previous
 if(p==='teacher'&&page!=='teacher'&&!presenting){previous=state;state=JSON.parse(JSON.stringify(state));state.done=[];state.stepsByLesson.fill(0);state.step=0}
 presenting=['show','recap','pilotShow'].includes(p)
 if(!['pilot','pilotShow'].includes(p))trial=null
 if(p!=='lesson')whole=false
 page=p
 document.body.className=p
 $('nav').innerHTML=['Học sinh','Giáo viên','Phụ huynh'].map((x,j)=>{
   const dest=['home','teacher','parents'][j]
   return btn(x,`render('${dest}')`,['user','slide','heart'][j],'',([ 'teacher','parents'].includes(p)?p:'home')===dest?'aria-current="page"':'')
 }).join('')
 $('#notice').textContent=guest?'Máy chung · Không lưu. Tải lại để trở về phiên trước.':warning
 $('main').innerHTML=({home,lesson,map:route,lab,teacher,parents,show:lesson,summary,recap,pilot,pilotShow:pilot})[p]()
 $('footer').textContent=(single?limit+' ':'')+'Sao Kids · V1.3-pilot · '+(guest?'Phiên tạm thời':'Tiến độ tự đánh dấu trên trình duyệt này')
 $('#live').textContent=presenting?'':state.done.length+'/12 buổi đã đánh dấu'
 const target=focus?$('#'+focus):$('h1')
 if(!focus){target.tabIndex=-1;window.scrollTo(0,0)}
 target.focus({preventScroll:!focus})
 if(focus==='current-step')$('.step').scrollIntoView({block:'start'})
}
document.addEventListener('keydown',e=>{
 if(e.ctrlKey||e.metaKey||e.altKey||e.isComposing)return
 if(e.key==='Escape')return render(presenting?'teacher':'home')
 if(e.target.closest('input,textarea,select,[contenteditable]'))return
 if(useKey&&(/^[a-z]$/i.test(e.key)||e.key==='Backspace')){
   e.preventDefault();useKey(e.key==='Backspace'?'Xóa':e.key.toUpperCase())
 }
 if(!presenting||!['ArrowLeft','ArrowRight'].includes(e.key))return
 e.preventDefault()
 if(page==='pilotShow'){phase(trial.phase+(e.key==='ArrowRight'?1:-1));return}
 if(page==='recap'){if(e.key==='ArrowLeft')move(11,2);return}
 const pos=state.i*3+state.step+(e.key==='ArrowRight'?1:-1)
 if(pos>=0&&pos<=36)move(Math.floor(pos/3),pos%3)
})
readProgress()
render('home')

document.addEventListener('click',e=>{
 const a=e.target.closest('a[download]')
 if(!a||single)return
 const path=a.getAttribute('href')
 if(!downloads[path])return
 e.preventDefault()
 const copy=document.createElement('a')
 copy.download=path.split('/').pop()
 copy.href=URL.createObjectURL(new Blob([Uint8Array.from(atob(downloads[path]),c=>c.charCodeAt(0))],{type:'application/octet-stream'}))
 copy.click()
 setTimeout(()=>URL.revokeObjectURL(copy.href),30000)
})

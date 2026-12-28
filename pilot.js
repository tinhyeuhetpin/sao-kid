let trial
const act=(label,code,active=false)=>btn(label,code,'',active?'primary':'','aria-pressed="'+active+'"')
const cash=n=>n.toLocaleString('vi-VN')+' đ'
function beginTrial(variant=false){
 trial={phase:0,alt:variant,guide:false,model:false,office:0,msg:'',errors:0,guess:-1,
  folders:[],source:-1,operation:'',original:[true,true],dest:['',''],history:[],safe:false,
  end:5,changed:false,undone:false,large:false,dark:false,unit:false,mini:false}
 render(presenting?'pilotShow':'pilot')
}
function refresh(msg='',target='taskFocus'){
 trial.msg=msg
 $('main').innerHTML=pilot()
 const node=document.getElementById(target)
 node.focus({preventScroll:true})
 const r=node.getBoundingClientRect()
 if(msg&&target.startsWith('cell'))document.getElementById('reply').scrollIntoView({block:'nearest'})
 if(r.top<0||r.bottom>innerHeight)node.scrollIntoView({block:'center'})
}
function phase(n){
 if(n<0||n>3)return
 Object.assign(trial,{phase:n,guide:false,model:false})
 refresh()
}
function guess(k){
 trial.guess=k
 const correct=k===pilots[state.i].correct
 refresh((correct?'Em đã chọn một cách hợp lý. ':'Cùng kiểm tra lại nhé. ')+['Quan sát xem Tam còn bản gốc không.','Đếm các ngày mà công thức đã lấy.','So sánh tên cột C với cột D.'][[2,7,10].indexOf(state.i)])
}
function pilot(){
 const {i,age}=state,t=trial,d=pilots[i],s=t.phase
 const altStory={2:'Lần này hãy cất thư trước tranh. Giữ lại cả hai bản gốc trong Tam.',7:'Sao đổi khoản thứ Hai thành 2.000 đ. Công thức =SUM(B2:B5) chỉ hiện 32.000 đ.',10:'Đơn hàng tăng lên ba hộp Sữa. Sao đang ghi tiền cả ba hộp lên biển.'}
 const intro=t.alt?altStory[i]:d.story
 let content
 if(!s){
  content=`<div class="predict">${robot()}<p>${intro}</p></div><h2>${d.ask}</h2>
  <div class="actions">${d.options.map((x,k)=>act(x,`guess(${k})`,t.guess===k)).join('')}</div>`
 }else if(s===1)content=({2:warehouse,7:piggy,10:poster})[i]()
 else if(s===2)content=realWork()
 else content=`<h2>${d.reflect}</h2><p>Hãy chỉ vào sản phẩm thật và nói với bạn cách em kiểm tra.</p>
 ${btn('Thử dữ kiện khác','beginTrial(!trial.alt)','star')}`
 const hint=i===7&&s===1&&t.errors===1?'Thứ Sáu ở hàng nào?':d.hint
 const demo=t.alt&&i===7?'B7 =SUM(B2:B6) được 42.000 đ. Mục tiêu 100.000 đ nên còn thiếu 58.000 đ.':t.alt&&i===10?d.demo.replace('hai hộp','ba hộp'):d.demo
 return `<div class="row pilotTop">${goPage('Hướng dẫn V1.2',presenting?'show':'lesson','back')}
 ${presenting?goPage('Thoát trình chiếu','teacher','back'):ageSelect()+mapBtn()}</div>
 <div class="row"><h1>${sites[i]}</h1><b>B${num(i)} · ${group()}</b></div>
 <div class="phasebar">${phases.map((x,k)=>btn((k+1)+' · '+x,`phase(${k})`,'','',k===s?'aria-current="step"':'')).join('')}</div>
 <div class="workbench"><article class="card challenge">
 <div id="taskFocus" tabindex="-1"><b class="tag">${phases[s]}${t.alt?' · Lượt mới':''}</b></div>
 <div role="status" id="reply">${t.msg}</div>${content}
 
 <div class="row controls">${s?btn('Quay lại',`phase(${s-1})`,'back'):''}
 ${s<3?btn(phases[s+1]+icon('next'),`phase(${s+1})`,'','primary'):goPage('Trở về bài học',presenting?'show':'lesson','check','primary')}</div></article>
 <aside class="card coach"><h2>Robot Sao</h2>
 ${btn(t.guide?'Ẩn gợi ý':'Gợi ý','trial.guide=!trial.guide;refresh(trial.msg,"help")','star','','id="help"')}
 ${t.guide?'<p>'+hint+'</p>':''}
 ${btn(t.model?'Ẩn đáp án':presenting?'Thầy làm mẫu':'Xem mẫu','trial.model=!trial.model;refresh(trial.msg,"demo")','slide','','id="demo"')}
 ${t.model?'<p>'+demo+'</p>':''}
 ${btn('Đổi dữ kiện','beginTrial(!trial.alt)','doc')}
 ${btn('Chơi lại','beginTrial(trial.alt)','back')}
 <small>Em có thể chọn bất kỳ phần nào. Web chỉ mô phỏng, thầy sẽ xem bài trên máy.</small></aside></div>`
}
function realWork(){
 const {i,age}=state,t=trial,steps=pilots[i].office,k=t.office
 let text=steps[k]
 if(i===2&&age&&k===0)text+=' Tạo thêm Anh và Thu bên trong Quay-Sao.'
 if(i===2&&age&&k===1)text+=' Đưa tranh vào Anh và thư vào Thu.'
 if(i===7&&k===0)text+=' '+amounts().map(cash).join(' · ')
 if(i===7&&k===3)text+=' Dùng '+(age?'D2:D6':'D2:D4')+'.'
 if(i===10&&age&&k===1)text+=' Tự dàn trang và nói lý do em sửa.'
 return `<h2>${text}</h2>${i===7&&!single?'<details><summary>Bản trống dự phòng</summary>Chỉ tải khi mất bản đã làm. Lưu với tên khác để giữ tệp cũ. '+link('Tap/'+fileFor(i),'Tải bản trống')+'</details>':i===10?link('Tap/Ap-phich.pptx','Bài tập PowerPoint'):''}
 <p>Việc ${k+1} / ${steps.length}</p><div class="actions">${k?btn('Việc trước','trial.office--;refresh()'):''}
 ${k<steps.length-1?btn('Việc tiếp','trial.office++;refresh()','next','primary'):''}</div>`
}
const names=['Bien-hieu.png','Thu.txt']
function placeFile(folder){
 const t=trial,k=t.source
 if(k<0||!t.operation)return refresh('Chọn tệp trong Tam và cách chép trước nhé.')
 t.history.push({original:[...t.original],dest:[...t.dest]})
 t.dest[k]=folder
 const moved=t.operation==='move'
 if(moved)t.original[k]=false
 t.source=-1;t.operation=''
 const correct=!state.age||folder===['Anh','Thu'][k]
 refresh(moved?'Bản gốc đã rời Tam vì em chọn Di chuyển. Hoàn tác để lấy lại.':!correct?'Sai thư mục. Chọn lại bản gốc và đặt tranh vào Anh, thư vào Thu để sửa vị trí bản sao.':'Đúng chỗ! Tam vẫn còn bản gốc vì em chọn Sao chép.')
}
function undoFile(){
 Object.assign(trial,trial.history.pop(),{source:-1,operation:''})
 refresh('Đã hoàn tác. Kiểm tra lại hai nơi nhé.')
}
function warehouse(){
 const t=trial,creator=state.age,folders=creator?['Anh','Thu']:['Quay-Sao']
 const success=t.dest.every((x,j)=>x===folders[creator?j:0])&&t.original.every(Boolean)
 const task=creator&&t.folders.length<2?'Tạo hai thư mục con để phân loại tranh và thư.':success?'Người lạ xin ảnh riêng để đổi quà. Em làm gì?':t.original.includes(false)?'Tìm lại bản gốc trong Tam.':t.source<0?'Chọn '+(t.alt?'thư rồi tranh':'tranh rồi thư')+' trong Tam.':!t.operation?'Em muốn làm gì với '+names[t.source]+'?':'Chọn nơi nhận trong Quay-Sao.'
 return `<h2>${task}</h2><div class="bins"><section><b>${icon('folder')} Tam</b>
 ${(t.alt?[1,0]:[0,1]).map(k=>t.original[k]?act(names[k],`trial.source=${k};trial.operation='';refresh()`,t.source===k):'<p>Đã chuyển '+names[k]+'</p>').join('')}</section>
 <section><b>${icon('folder')} Quay-Sao</b>
 ${folders.map(f=>creator&&!t.folders.includes(f)?btn('Tạo '+f,`trial.folders.push('${f}');refresh('Đã tạo thư mục ${f}.')`):`<div>${btn('Đặt vào '+f,`placeFile('${f}')`)}<small>${names.filter((_,j)=>t.dest[j]===f).join(', ')||'Trống'}</small></div>`).join('')}</section></div>
 <div class="actions">${t.source>=0?act('Sao chép',"trial.operation='copy';refresh()",t.operation==='copy')+act('Di chuyển',"trial.operation='move';refresh()",t.operation==='move'):''}
 ${t.history.length?btn('Hoàn tác','undoFile()','back'):''}</div>
 ${success?btn('Gửi ảnh',"trial.safe=false;refresh('Ảnh có thể lộ nơi ở. Đừng gửi cho người lạ.')")+btn('Dừng và báo người lớn',"trial.safe=true;refresh('Đúng rồi! Em giữ ảnh riêng và nhờ người lớn tin cậy giúp.')"):'<small>Chọn tệp → chọn thao tác → chọn nơi nhận. Mỗi tệp có một vị trí nhận trong mô phỏng.</small>'}`
}
function amounts(){
 const values=initialMoney.slice()
 values[0]=trial.changed?25000:trial.alt?2000:5000
 return values
}
function selectEnd(n){
 trial.end=n
 if(n!==6)trial.errors++
 refresh(n===7?'B7 là ô tổng. Cộng chính nó sẽ tạo tham chiếu vòng.':n===6?'Đủ năm ngày! Công thức dừng trước ô tổng.':n===5?'Em bỏ sót một ngày. Thứ Sáu ở hàng nào?':'Vùng kết thúc quá sớm. Đếm lại năm ngày từ thứ Hai.','cell'+n)
}
function piggy(){
 const t=trial,values=amounts(),sum=values.slice(0,t.end-1).reduce((x,y)=>x+y,0),ok=t.end===6
 const ask=ok?(t.changed?'Đọc số tiền còn thiếu rồi hoàn tác.':t.undone?'Tổng đã trở về như cũ. Em giải thích được vì sao không?':'Nếu B2 thành 25.000 đ, em còn thiếu bao nhiêu?'):'Chọn ô cuối để cộng đủ năm ngày.'
 return `<h2>${ask}</h2><div class="ledger"><table><tr><th>A · Ngày</th><th>B · Chọn ô cuối</th></tr>
 ${[...weekday,'Tổng'].map((x,k)=>`<tr><td>${x}</td><td class="${k+2<=t.end?'range':''}">${btn('B'+(k+2)+' · '+(k===5?t.end===7?'Lỗi':cash(sum):cash(values[k])),`selectEnd(${k+2})`,'','',`id="cell${k+2}" aria-pressed="${t.end===k+2}"`)}${(t.errors>=2||t.guide)&&(k===0||k===4)?'<small>◆ '+(k?'Cuối':'Đầu')+'</small>':''}</td></tr>`).join('')}</table>
 <div><code>=SUM(B2:B${t.end})</code><p>${t.changed?'Sau khi đổi':'Ban đầu'} · Tổng sai ${t.changed?cash(sum-values[4]):t.alt?'32.000 đ':'35.000 đ'} nếu dừng ở B5.</p>
 <b>B8 · Mục tiêu 100.000 đ</b>
 ${ok?`<p>B7 · Tổng đã có <strong>${cash(sum)}</strong></p><p>B9 · Còn thiếu <strong>${cash(100000-sum)}</strong></p>
 ${btn(t.changed?'Hoàn tác':'Đổi B2',t.changed?"trial.changed=false;trial.undone=true;refresh('B2 đã trở lại giá trị đầu.')":"trial.changed=true;refresh('Tổng tăng, nên phần còn thiếu giảm cùng một lượng.')",'table')}`:'<p>Kiểm tra vùng cộng trước khi tính số còn thiếu.</p>'}</div></div>`
}
function poster(){
 const t=trial,qty=t.alt?3:2
 return `<h2>Chỉnh một chi tiết rồi thử đọc từ xa.</h2>
 ${table([['A · Món','B · Hộp','C · Đơn giá','D · Thành tiền'],['Sữa',qty,'C3 · 10.000','D3 · '+cash(qty*10000)]])}
 <div class="design"><div class="bill ${t.dark?'dark':''} ${t.large?'large':''} ${t.mini?'mini':''}">
 <div class="milk" aria-hidden="true">✦</div><strong>SỮA</strong><div>${cash(t.unit?10000:qty*10000)} / hộp</div></div>
 <div class="adjust">${act('Tương phản cao',"trial.dark=!trial.dark;refresh(trial.dark?'Nét đậm hơn trên nền sáng.':'Hãy thử so nét chữ với nền.')",t.dark)}
 ${act('Chữ lớn',"trial.large=!trial.large;refresh('Kiểm tra giá có còn nằm trọn trong khung không.')",t.large)}
 ${act('Giá C3',"trial.unit=true;refresh('C3 là giá mỗi hộp. Đối chiếu với bảng trước khi in.')",t.unit)}
 ${act('Giá D3',"trial.unit=false;refresh('D3 là tiền của cả đơn. Em cần giá một hộp ở cột nào?')",!t.unit)}
 ${act(t.mini?'Phóng lại':'Xem bản nhỏ',"trial.mini=!trial.mini;refresh('Nhờ bạn nhìn 5 giây, quay đi và đọc lại tên món cùng giá. Em sẽ sửa chi tiết nào?')",t.mini)}</div></div>`
}

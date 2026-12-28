const games=['Bắt sao','Bàn phím','Gõ có dấu','Đố vui','Tính tiền','Phiếu bầu']
const gameIcons=['mouse','keys','doc','star','table','chart']
const embedded={'0-0':0,'1-0':1,'1-1':2,'2-2':3,'6-1':4,'7-2':4,'8-2':5}
const questions=[
 ['Người lạ xin ảnh riêng. Em sẽ làm gì?','Dừng và báo người lớn','Gửi ngay','Ảnh có thể để lộ thông tin riêng.'],
 ['Phím nào giúp hoàn tác?','Ctrl + Z','Ctrl + S','Ctrl + Z hủy thao tác vừa làm.'],
 ['Hai hộp sữa giá 10.000 đồng mỗi hộp có tổng bao nhiêu?','20.000 đồng','10.000 đồng','Cần nhân đơn giá với 2.'],
 ['Hàm nào tính tổng?','SUM','MAX','SUM cộng các số, MAX tìm số lớn nhất.'],
 ['Lưu bài bằng phím nào?','Ctrl + S','Ctrl + C','Ctrl + S lưu bài, Ctrl + C sao chép.']]
let useKey=null
function gameButton(j){return btn(games[j],`play(${j},this)`,gameIcons[j],'gameBtn')}
function play(j,trigger,round=0){
 useKey=null
 const box=trigger.closest('.practice').querySelector('.game')
 document.querySelectorAll('.game').forEach(el=>el.replaceChildren())
 box.innerHTML=`<h3 tabindex="-1">${games[j]}</h3><div class="board"></div><p role="status"></p>${btn('Chơi lại','play('+j+',this)')}`
 const board=box.querySelector('.board'), msg=box.querySelector('p'), say=t=>msg.textContent=t
 box.querySelector('h3').focus()
 if(j===0){
   board.innerHTML='Đưa con trỏ vào ngôi sao rồi bấm 5 lần, mỗi lần ở một chỗ.<div class="arena"><button aria-label="Sao" class="hit">★</button></div>'
   let count=0
   board.querySelector('button').onclick=function(){
     if(++count===5){this.parentNode.remove();say('Em bắt đủ 5 sao rồi! Con trỏ nằm trong hình khi em bấm.');return}
     this.style.left=Math.random()*(this.parentNode.clientWidth-60)+'px'
     this.style.top=Math.random()*110+'px'
     say('Đã bắt '+count+'/5 sao.')
   }
 }else if(j===1){
   board.innerHTML='Tìm chữ để ghép SAO. Em có thể bấm trên màn hình hoặc gõ phím.<div class="screen"></div><div class="keys">'+[...'QWERTYUIOPASDFGHJKLZXCVBNM','Xóa'].map(c=>'<button>'+c+'</button>').join('')+'</div>'
   let word=''
   useKey=c=>{
     word=c==='Xóa'?word.slice(0,-1):(word+c).slice(0,3)
     board.querySelector('.screen').textContent=word||'…'
     say(word==='SAO'?'Chính xác! Ba chữ đã đúng thứ tự.':'SAO'.startsWith(word)?'Tiếp theo là '+ 'SAO'[word.length]:'Chưa đúng thứ tự. Bấm Xóa để sửa.')
   }
   board.querySelectorAll('button').forEach(b=>b.onclick=()=>useKey(b.textContent))
   useKey('Xóa')
 }else if(j===2){
   const target=['Bé vẽ cá.','Quầy Bánh Sao','Sữa và táo'][round%3]
   board.innerHTML=`<label>Gõ câu <b>${target}</b><input autocomplete="off" aria-label="Gõ câu"></label>${round%3===0?'Telex có sẵn cho câu này. Gõ Bes vex cas. hoặc dùng bộ gõ của máy.':''}`+btn('Câu khác',`play(2,this,${round+1})`)
   const input=board.querySelector('input')
   input.focus()
   input.oninput=e=>{
     if(e.isComposing)return
     if(round%3===0&&e.data&&input.selectionStart===input.value.length){
       const converted=input.value.replace(/\bBes$/,'Bé').replace(/\bvex$/,'vẽ').replace(/\bcas$/,'cá')
       if(converted!==input.value)input.value=converted
     }
     say(input.value.normalize('NFC')===target?'Chính xác! Chữ hoa, dấu và khoảng trắng đều khớp.':'Kiểm tra chữ hoa, dấu và khoảng trắng.')
   }
 }else if(j===3){
   const [q,ok,no,why]=questions[round%questions.length]
   board.innerHTML='<p>'+q+'</p>'+(round%2?[ok,no]:[no,ok]).map(t=>'<button>'+t+'</button>').join('')+btn('Câu khác',`play(3,this,${round+1})`)
   board.querySelectorAll('button:not([onclick])').forEach(b=>b.onclick=()=>say((b.textContent===ok?'Đúng rồi! ':'Em thử lại nhé. ')+why))
 }else if(j===4){
   board.innerHTML='Mỗi hộp sữa giá 10.000 đồng. Đổi số lượng từ 2 lên 3 nhé!<label>Số hộp <input type="number" value="2" min="0" max="99" required></label>'
   const q=board.querySelector('input')
   q.oninput=()=>say(q.checkValidity()?q.value+' × 10.000 = '+(q.value*10000).toLocaleString('vi-VN')+' đồng. Đơn giá vẫn như cũ.':'Nhập số nguyên từ 0 đến 99.')
   q.oninput()
 }else{
   const v=votes.slice(0,state.age?5:3)
   board.innerHTML='Thêm phiếu và xem món nào dẫn đầu.'+v.map((x,k)=>`<div><button>+ ${goods[k]}</button> <span></span><div class="bar"></div></div>`).join('')
   function draw(){
     const high=Math.max(...v),leaders=goods.filter((_,k)=>v[k]===high)
     board.querySelectorAll('button').forEach((b,k)=>{
       b.nextElementSibling.textContent=v[k]+' phiếu'
       b.parentNode.lastElementChild.style.width=100*v[k]/high+'%'
       b.onclick=()=>{v[k]++;draw()}
     })
     say((leaders.length>1?'Hòa • ':'Dẫn đầu • ')+leaders.join(', ')+' có số phiếu cao nhất ('+high+').')
   }
   draw()
 }
}

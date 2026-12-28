const areas=['Cổng chuột','Nhà in','Chợ vườn','Xưởng màu','Sân khấu']
const sites=['Bến Họa sĩ','Bưu điện','Kho hạt giống','Nhà in','Xưởng thiệp','Nhà điều hành','Chợ vườn','Nhà heo đất','Vườn bình chọn','Sân khấu kể chuyện','Xưởng áp phích','Hội chợ']
const anchors=[[20,62],[23,34],[78,28],[80,66],[52,40]]
const detailsAt=[[10,84],[15,10],[96,4],[98,74],[54,16]]
Object.assign(paths,{
 paint:'M4 18C-3 8 9-2 18 4q8 6 0 11h-5q-2 0-1 3 2 6-8 0ZM6 11h1m2-4h1m4 0h1m2 4h1',
 mail:'M2 5h20v14H2zM2 6l10 8L22 6',
 card:'M2 5l17-2 2 15-17 3zM9 14l-2-3q-1-4 3-2 4-3 4 1l-4 5zM16 7h.2',
 calendar:'M3 5h18v16H3zM7 3v5M17 3v5M3 11h18M8 16l2 2 5-5',
 pig:'M5 8q4-5 10-2l4-2v5l3 2v5l-4 1-2 4h-3v-2H9v2H6l-1-4q-4-4 0-9M4 12Q1 12 1 9m9-1h3m3 3h.1',
 poster:'M4 2h16v17H4zM7 6h10M6 16l4-5 3 3 2-2 3 4M9 19l-2 3m8-3 2 3'
})
const symbols='paint mail folder doc card calendar table pig chart slide poster mic'.split(' ')
let area=0
function chooseMode(mode){
 state.island=mode
 save()
 render('map')
}
function chooseArea(k){
 area=k
 $('#explore').innerHTML=islandContent()
 $('#region').focus({preventScroll:true})
 if(matchMedia('(max-width:800px)').matches)$('#explore').scrollIntoView()
}
function continueBtn(){
 const {i,step}=state
 return btn(`Tiếp tục B${num(i)} · Bước ${step+1}`,'move(state.i)','next','primary')
}
function route(){
 area=stage(state.i)
 return `<div class="row switch">${backHome()}<div class="modes">
 ${btn('Danh sách','chooseMode(false)','doc','','aria-pressed="'+!state.island+'"')}
 ${btn('Bản đồ','chooseMode(true)','map','','aria-pressed="'+state.island+'"')}</div>${continueBtn()}</div>`+
 (state.island?`<div id="explore">${islandContent()}</div>`:listRoute())
}
function islandContent(){
 const {i,done}=state
 const flowers=k=>done.filter(j=>stage(j)===k).length
 const zone=(k,cls)=>btn(`<span>${areas[k]}</span>${flowers(k)?'<span class="bloom" aria-label="Số dấu">✿ '+flowers(k)+'</span>':''}`,`chooseArea(${k})`,'',cls,
 `style="--x:${anchors[k][0]}%;--y:${anchors[k][1]}%" aria-label="${areas[k]}" ${area===k?'aria-current="location"':''}`)
 return `<div class="row intro"><h1>Đảo Hội Chợ</h1><b>${done.length}/12 buổi đã đánh dấu</b></div>
 <div class="atlas">
 <div class="zones">${areas.map((_,k)=>zone(k,'zone')).join('')}</div>
 <div class="isle" style="--cx:${detailsAt[area][0]}%;--cy:${detailsAt[area][1]}%">
 ${document.getElementById('land').innerHTML}
 ${areas.map((_,k)=>zone(k,'pin')).join('')}</div>
 <section class="card stops"><b>Khu ${area+1} / 5</b><h2 id="region" tabindex="-1">${areas[area]}</h2>
 ${sites.map((x,j)=>stage(j)!==area?'':btn(`<span>${x}<small>B${num(j)} · ${data[j][0]}</small>${done.includes(j)?'<small>✿ Đã đánh dấu</small>':''}</span>`,`move(${j})`,symbols[j],'destination',j===i?'aria-current="step"':'')).join('')}
 <div class="recent"><b>${state.started?'Đang học':'Bắt đầu'} · B${num(i)}</b><br>${data[i][0]} · Bước ${state.step+1}</div></section></div>`
}

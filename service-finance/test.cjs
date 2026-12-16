const assert=require('node:assert/strict'),fs=require('fs')
const nodes={},document={getElementById:k=>nodes[k]??={value:'All zones',selectedIndex:0}},localStorage={}
let warning
const alert=x=>warning=x,FormData=class{constructor(){return Object.entries({mo:'Jan',z:'South',acc:'6200 Facilities',amt:1000})}}
eval(fs.readFileSync('dist/index.html','utf8').split('<script>')[1].split('</script>')[0]+`
assert.equal(report.length,12)
assert.equal(sum(report,'Profit'),sum(base,'revenue')-base.reduce((s,r)=>s+cost(r),0)-sum(gl,'actual'))
console.log(sum(report,'Profit'),base.filter(r=>cost(r)>r.revenue).length)
const csv=[fields,...base.map(Object.values)].join('\\n')
assert.deepEqual(parse(csv),base)
assert.throws(()=>parse(csv+'\\n'+Object.values(base[0])))
assert.throws(()=>parse(csv.replace('Jan','Bad')))
for(let z of ['All zones',...zones])for(let i=0;i<17;i++){
$('zone').value=z;$('period').selectedIndex=i
for(tab=0;tab<7;tab++){render();if(tab==6){assert.equal(report[0]['Payroll difference'],0);assert.equal(report[0]['Movement difference'],0)}}}
tab=5;$('zone').value='South';$('period').selectedIndex=0;render()
for(let i=0;i<2;i++)$('je').onsubmit({preventDefault(){}})
assert.equal(warning,'Duplicate journal')
advance(0);assert.equal(report[0].status,'Approved');advance(0);assert.equal(report[0].status,'Posted');assert.equal(report[0].credit,1000)
assert.equal(base.length,120000)
assert.equal(gl.length,7248)
assert.equal(hr.length,48)
tab=0;render()
const after=sum(report,'Profit')
advance(0)
assert.equal(sum(report,'Profit'),after+1000)
tab=3;query='OU-100001';$('zone').value='All zones';render()
assert.equal(report.length,1)
clearFilters();assert.equal(report.length,120000)
flip(1);assert.equal(page,1)
loss=true;render();assert.equal(report.length,24113)
assert.throws(()=>parse(csv.replace('2026-01','2026-13')))
console.log('PASS')
`)

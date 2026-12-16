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
console.log('PASS')
`)

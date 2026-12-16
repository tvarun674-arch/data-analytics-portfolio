// Generate the baseline CSVs from the same deterministic model as the dashboard.
const fs=require('node:fs')
const source=fs.readFileSync('dist/index.html','utf8').split('<script>')[1]
const document={getElementById:()=>({})}
eval(source.slice(0,source.indexOf('let page='))+`
fs.mkdirSync('data',{recursive:true})
for(const [name,rows] of Object.entries({Orders:base,GL:gl,Workforce:hr})){
 fs.writeFileSync('data/'+name+'.csv',[Object.keys(rows[0]),...rows.map(Object.values)].join('\\r\\n')+'\\r\\n')
 console.log(name,rows.length)
}
`)

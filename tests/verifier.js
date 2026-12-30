// Page des trajets et radars : node tests/verifier.js
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),R=path.join(__dirname,'..');let ko=0;
const ck=(n,v,x)=>{if(!v)ko++;console.log(v?'ok':'KO',n,v?'':x??'')},TY={html:'text/html; charset=utf-8',json:'application/json',png:'image/png',jpg:'image/jpeg'};
const srv=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));if(!f.startsWith(R)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end()}r.writeHead(200,{'Content-Type':TY[f.split('.').pop()]||'text/plain'});r.end(fs.readFileSync(f))});
srv.listen(0,'127.0.0.1',async()=>{const B='http://127.0.0.1:'+srv.address().port+'/',b=await chromium.launch();try{
 const ix=JSON.parse(fs.readFileSync(R+'/radars/index.json','utf8')),h=fs.readFileSync(R+'/index.html','utf8'),py=fs.readFileSync(R+'/scripts/update_radars.py','utf8');
 ck('aucun fichier pour l\'Allemagne et la Suisse',!fs.existsSync(R+'/radars/DE.json')&&!fs.existsSync(R+'/radars/CH.json')&&!/"(DE|CH)"/.test(JSON.stringify(ix)));
 ck('Allemagne et Suisse coupées dans la page',/BANNED = \{DE: 1, CH: 1\}/.test(h));ck('pas de position exacte en France',!/EXACT_OK = \{[^}]*FR/.test(h));ck('script sans Allemagne ni Suisse',!/COUNTRIES = \[[^\]]*"(DE|CH)"/.test(py));
 for(const f of fs.readdirSync(R+'/radars'))try{JSON.parse(fs.readFileSync(R+'/radars/'+f,'utf8'));ck('radars '+f,true)}catch(e){ck('radars '+f,false,e.message)}
 await Promise.all([[390,'light'],[390,'dark'],[1280,'light'],[1280,'dark']].map(async([w,cs])=>{const c=await b.newContext({viewport:{width:w,height:820},colorScheme:cs}),p=await c.newPage(),er=[];p.on('pageerror',e=>er.push(e.message));
  // rien ne sort vers internet pendant le test
  await p.route(u=>!u.href.startsWith(B)&&/^http/.test(u.protocol),r=>r.abort());await p.goto(B);await p.waitForTimeout(1500);
  ck(w+' '+cs+' sans erreur',!er.length,er.join(' | '));ck(w+' '+cs+' rien ne dépasse',await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));ck(w+' '+cs+' contenu affiché',(await p.innerText('body')).trim().length>20);
 }));
 }catch(e){ck('test arrêté : '+e.message.slice(0,300),false)}await b.close();srv.close();console.log(ko?ko+' échec(s)':'Tout passe');process.exit(ko?1:0)});

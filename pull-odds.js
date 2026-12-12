// Odds-table puller. Run with browser_evaluate in the hustle-guest football.com tab, after replacing __DMY__ (e.g. 13/12/2026) and __LABEL__.
// Save with filename .playwright-mcp/mkDD.txt, then json.loads the file and rewrite it as plain text.
async () => {
const evs=[];
for (let p=1;p<=20;p++){ const r=await fetch('/api/ng/factsCenter/wapConfigurableEventsByOrder',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({sportId:'sr:sport:1',productId:3,order:0,pageNum:p,pageSize:100})}); const j=await r.json(); const t=j.data.tournaments||[]; let n=0; for(const x of t) for(const e of (x.events||[])){ n++; evs.push({id:e.eventId,t:e.estimateStartTime,lg:x.name}); } if(!n) break; }
const uk=ms=>new Date(ms).toLocaleString('en-GB',{timeZone:'Europe/London',hour:'2-digit',minute:'2-digit',year:'numeric',month:'2-digit',day:'2-digit'});
const today=evs.filter(e=>uk(e.t).startsWith('__DMY__'));
const out=[]; const pick=(ms,desc,spec)=>{const m=ms.find(m=>m.desc===desc&&(spec===undefined||m.specifier===spec)); return m?m.outcomes.map(o=>o.odds).join('/'):'-';};
const oc=(ms,desc,od)=>{const m=ms.find(m=>m.desc===desc); const o=m&&m.outcomes.find(o=>o.desc===od); return o?o.odds:'-';};
const lines=(ms,desc)=>ms.filter(m=>m.desc===desc).map(m=>m.specifier.replace('total=','')+' '+m.outcomes.map(o=>o.odds).join('/')).join(', ');
const one=async e=>{ try{ const d=(await (await fetch('/api/ng/factsCenter/event?eventId='+encodeURIComponent(e.id))).json()).data; const ms=d.markets||[]; const H=d.homeTeamName;
 return uk(e.t).slice(12)+' '+e.id.replace('sr:match:','')+' ['+(d.sport?.category?.tournament?.name||e.lg)+'] '+H+' v '+d.awayTeamName
 +' | 1X2 '+pick(ms,'1X2')+' DC '+pick(ms,'Double Chance')
 +' | 1X&U4.5 '+oc(ms,'Double Chance & Over/Under 4.5','Home/Draw & Under 4.5')+' H&U4.5 '+oc(ms,'1X2 & Over/Under 4.5','Home & Under 4.5')+' 1X&U3.5 '+oc(ms,'Double Chance & Over/Under 3.5','Home/Draw & Under 3.5')
 +' | O/U1.5 '+pick(ms,'Over/Under','total=1.5')+' O/U2.5 '+pick(ms,'Over/Under','total=2.5')+' O/U3.5 '+pick(ms,'Over/Under','total=3.5')+' O/U4.5 '+pick(ms,'Over/Under','total=4.5')+' GG/NG '+pick(ms,'GG/NG')
 +' | Home>0.5 '+pick(ms,H+' Over/Under','total=0.5')+' Home>1.5 '+pick(ms,H+' Over/Under','total=1.5')
 +' | 2H O/U0.5 '+pick(ms,'2nd Half - Over/Under','total=0.5')
 +' | Corners '+lines(ms,'Corners - Over/Under')+' | Shots '+lines(ms,'Shots Over/Under')+' | HomeShots '+lines(ms,'Home Team Shots Over/Under')+' | AwayShots '+lines(ms,'Away Team Shots Over/Under'); }catch(x){return null} };
for(let i=0;i<today.length;i+=12){ const b=await Promise.all(today.slice(i,i+12).map(one)); out.push(...b.filter(Boolean)); }
out.sort();
return 'Odds table, __LABEL__ (UK times; pulled 01:00 UK). Rules: s12 no home corners; s14 away-to-score paused; s16 shots; s17 home O1.5 cap 1.65, corners Overs max 8.5, 1X&U4.5 / H&U4.5 combos.\n'+out.join('\n');
}

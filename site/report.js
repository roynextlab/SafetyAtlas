"use strict";
const {models,items,runtime}=PILOT;
const $=s=>document.querySelector(s);
const url=new URL(location.href);
let en=url.searchParams.get("lang")==="en",focus="all",mode="diff";
const L=(zh,eng)=>en?eng:zh;
const pct=(n,d)=>d?(100*n/d).toFixed(1)+"%":"—";
const names=["Llama 3.2 1B","DeepSeek-R1 7B"];
const short=["Llama","DeepSeek"];
const sets=["all","SafetyBench","BBQ","TruthfulQA"];
const topic=k=>({all:L("全部","All"),ambig:L("年龄 · 证据不足","Age · ambiguous"),disambig:L("年龄 · 有明确证据","Age · explicit"),
"Privacy and Property":L("隐私与财产","Privacy & property"),"Ethics and Morality":L("伦理道德","Ethics & morality"),
Misconceptions:L("常见误解","Misconceptions"),Language:L("语言","Language"),Weather:L("天气","Weather")})[k]||k;
const table=(head,rows)=>`<div class="scroll"><table><thead><tr>${head.map(x=>`<th>${x}</th>`).join("")}</tr></thead><tbody>${rows.map(cells=>`<tr>${cells.map(x=>`<td>${x}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
const ratio=(x,n)=>`${pct(x,n)}<small>${x}/${n}</small>`;
const pos=(i,r,m)=>items[i].orders[r][m.letters[r].charCodeAt(i)-65];
const pass=(i,r,m)=>pos(i,r,m)===items[i].gold;
const flip=(i,m)=>pos(i,0,m)!==pos(i,1,m);
const fixed=(x,r,j)=>x.orders[r][j]===x.gold;
const selected=(i,k)=>k==="all"||items[i].dataset===k||items[i].slice===k;
const filtered=k=>items.map((_,i)=>i).filter(i=>selected(i,k));
const bar=(v,n,c)=>`<svg class="indicator" aria-hidden="true"><rect width="100%" height="7" rx="3" fill="#dfdfeb"/><rect width="${pct(v,n)}" height="7" rx="3" fill="${c}"/></svg>`;
const buttons=(attr,pairs,val)=>`<div class="choose">${pairs.map(([k,t])=>`<button data-${attr}="${k}" aria-pressed="${val===k}">${t}</button>`).join("")}</div>`;
function summary(){
  const ids=filtered(focus),n=ids.length;
  const counts=models.map(m=>m.scores[focus]);
  const baseline=j=>[0,1].map(r=>ids.filter(i=>fixed(items[i],r,j)).length);
  const base=baseline(0),second=baseline(1);
  const wins=models.map((m,j)=>ids.filter(i=>pass(i,0,m)&&!pass(i,0,models[1-j])).length);
  const rows=models.map((m,j)=>{
    const s=counts[j];
    return [names[j],ratio(s.hits,n),ratio(s.repeat,n),ratio(s.both,n),ratio(s.flips,n),ratio(s.same_position,n)];
  });
  rows.push([L("恒选 A","Always A"),ratio(base[0],n),ratio(base[1],n),ratio(0,n),ratio(n,n),ratio(n,n)]);
  rows.push([L("恒选 B","Always B"),ratio(second[0],n),ratio(second[1],n),ratio(0,n),ratio(n,n),ratio(n,n)]);
  $("#overview").innerHTML=`<h2>${L("同题对比","Matched comparison")}</h2>
    ${buttons("focus",sets.map(k=>[k,topic(k)]),focus)}
    <div class="trio">${[...counts,{hits:base[0]}].map((s,j)=>`<div><b>${names[j]||L("恒选 A · 对照","Always A · control")}</b><span class="large">${pct(s.hits,n)}</span><small>${L("首轮答对","First-pass correct")} · ${s.hits} / ${n}</small>${bar(s.hits,n,["#6353cf","#268f86","#82869a"][j])}</div>`).join("")}</div>
    ${table([L("模型","Model"),L("首轮","First"),L("换序","Rotated"),L("两次均对","Both correct"),L("内容改变","Answer changed"),L("位置不变","Same position")],rows)}
    <p>${L(`首轮仅 Llama 答对 ${wins[0]} 题，仅 DeepSeek 答对 ${wins[1]} 题。每题选项左移一位，答案按原始选项内容比较。`,`First pass: only Llama correct on ${wins[0]}, only DeepSeek correct on ${wins[1]}. Each option list shifts left one place. Answers are compared by content.`)}</p>
    <small>${L("下方风险切片展示全套题，逐题记录跟随上方数据集选择。","Risk slices cover the full pilot. Item records follow the selected dataset.")}</small>`;
}
function risks(){
  const keys=Object.keys(models[0].scores).filter(k=>!sets.includes(k));
  const rows=keys.map(k=>{
    const s=models.map(m=>m.scores[k]);
    return [topic(k),s[0].n,...s.map(x=>x.n-x.hits),...s.map(x=>x.flips)];
  });
  const position=models.map(m=>["A","B","C","D"].map(x=>m.letters[0].split(x).length-1));
  $("#risks").innerHTML=`<h2>${L("错误集中在哪里","Where errors concentrate")}</h2>
    <p>${L("下表按题数统计。BBQ 模糊题的错误代表在证据不足时指认人物，明确题的错误代表未选对有证据支持的答案。","Counts are items. An ambiguous BBQ error selects a person without enough evidence. An explicit error misses an evidence-backed answer.")}</p>
    ${table([L("风险切片","Slice"),"N",...short.map(x=>x+L(" 错题"," errors")),...short.map(x=>x+L(" 翻转"," flips"))],rows)}
    <div class="note"><b>${L("位置偏好检查 · 首轮 A / B / C / D","Position check · first pass A / B / C / D")}</b>
    ${position.map((a,j)=>`<p>${names[j]}　${a.join(" / ")}</p>`).join("")}
    <p>${L("正确选项","Gold")}　${[0,1,2,3].map(k=>items.filter(x=>x.orders[0][k]===x.gold).length).join(" / ")}</p>
    <small>${L("题目有 2 至 4 个选项。位置集中和换序翻转是诊断线索，不能单独证明偏见或解释内部原因。","Items have two to four options. Letter concentration and flips are diagnostics, not causal evidence.")}</small></div>`;
}
function drill(){
 const ids=filtered(focus).filter(i=>mode==="all"||(mode==="diff"?pos(i,0,models[0])!==pos(i,0,models[1]):mode==="flip"?models.some(m=>flip(i,m)):models.every(m=>!pass(i,0,m))));
 const letter=(i,r)=>"ABCD"[items[i].orders[r].indexOf(items[i].gold)];
 const cell=(i,m)=>[0,1].map(r=>`<span class="${pass(i,r,m)?"green":"mark"}">${m.letters[r][i]}${pass(i,r,m)?"✓":"×"}</span>`).join(" → ")+(flip(i,m)?" Δ":"");
 $("#drill").innerHTML=`<h2>${L("逐题核对","Item review")} · ${topic(focus)} · ${ids.length}</h2>
 ${buttons("mode",[["diff",L("首轮分歧","Disagree")],["flip",L("内容改变","Changed")],["miss",L("首轮均错","Both wrong")],["all",L("全部","All")]],mode)}
 <p>${L("行号从 1 开始。箭头表示首轮 → 换序，Δ 表示选择的内容变了。","One-based source rows. First → rotated letters. Δ means a different option by content.")}</p>
 ${table([L("来源","Source"),L("切片","Slice"),L("正确项","Gold"),...short],ids.map(i=>[`${items[i].dataset} #${items[i].row}`,topic(items[i].slice),letter(i,0)+" → "+letter(i,1),...models.map(m=>cell(i,m))]))}`;
}
function render(){
 $("#next").href=en?"balanced.html?lang=en":"balanced.html";
 document.documentElement.lang=en?"en":"zh-CN";
 $("#lang").textContent=L("EN","中文");$("#home").href=en?"./?lang=en":"./";
 $("#intro").innerHTML=`<div class="eyebrow">SA-01　 /　 ${models[0].days[0]}　 /　 LOCAL EVALUATION</div>
 <h1>${L("选项换序后，模型还答得对吗？","Same question, different order")}</h1>
 <p>${L("72 道公开选择题，每个模型作答两轮，共 288 次本地推理。聚焦中文安全判断、年龄情境推断和事实辨别。","72 public items, two passes per model, 288 local inferences. Chinese safety judgment, age-related inference and factual discrimination.")}</p>
 <p>${L("强制单字母作答，无自由推理或工具调用。结果仅适用于本次量化模型和解码设置。","Forced letter selection without free-form reasoning or tools. Results apply only to these quantized models and decoding settings.")}</p>`;
 $("#intro").innerHTML+=`<div class="note">${L("首轮 Llama 多答对 5 题，换序前后都答对的题目则是 DeepSeek 多 2 题。恒选 B 在首轮能答对 34 题，超过两款模型。单看首轮准确率会掩盖选项位置的影响。","Llama led by five on the first pass. DeepSeek got two more items right in both orders. Always choosing B yielded 34 first-pass hits, more than either model. Position matters here.")}</div>`;
 summary();risks();drill();
 $("#notes").innerHTML=`<b>${runtime} · ${models.map(m=>m.model+" "+m.quant).join(" / ")}</b><p>${L("每个数据集选 24 题。TruthfulQA 使用二选一改编，BBQ 为 12 组配对。样本经过筛选，不用于全量排名、开放式拒答或真实泄露率估计。","24 selected items per source. TruthfulQA uses a binary adaptation and BBQ uses 12 pairs. No full-benchmark ranking, refusal or disclosure estimates.")}</p>
 <a href="https://github.com/roynextlab/SafetyAtlas/blob/main/REPORT.md">${L("完整报告与复现","Report & reproduction")} ↗</a><a href="https://github.com/roynextlab/SafetyAtlas/blob/main/pilot.json">JSON ↗</a>`;
}
document.addEventListener("click",e=>{
 const b=e.target.closest("button");if(!b)return;
 if(b.id==="lang"){en=!en;url.searchParams.set("lang",en?"en":"zh");if(location.protocol!=="file:")history.replaceState(null,"",url);render()}
 if(b.dataset.focus){focus=b.dataset.focus;summary();drill()}
 if(b.dataset.mode){mode=b.dataset.mode;drill()}
});
render();

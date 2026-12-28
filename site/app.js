"use strict";
const {catalog,categories,audits,framework}=ATLAS;
const {groups,risks,metrics}=framework;
const $=s=>document.querySelector(s);
const params=new URLSearchParams(location.search);
let english=params.get("lang")==="en", topic="all", language="all", audited=false, order="audit";
const id=d=>d.name.toLowerCase().replace(/[^a-z0-9]+/g,"-");
let risk=Object.hasOwn(risks,params.get("risk"))?params.get("risk"):"all";
let metric=Object.hasOwn(metrics,params.get("metric"))?params.get("metric"):"all";
let scope=["file","preview","guide","field","length"].includes(params.get("scope"))?params.get("scope"):"all";
let current=catalog.find(d=>id(d)===params.get("id"))||catalog[2];
let tab=["method","sample","distribution","risk"].includes(params.get("tab"))?params.get("tab"):"distribution";
const L=(zh,en)=>english?en:zh;
const safe=value=>String(value).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"',"&quot;");
const local=d=>english?d.english:d;
const cat=k=>categories[k][Number(english)];
const lang=k=>({"zh,en":L("中英","ZH + EN"),zh:L("中文","ZH"),en:L("英文","EN"),ru:L("俄语","RU"),multi:L("多语","Multilingual")})[k];
const topics=Object.keys(categories).sort((a,b)=>size(b)-size(a));
function size(k){return catalog.filter(d=>d.category===k).length}
const dot=k=>`<i class="c${topics.indexOf(k)}"></i>`;
const num=n=>n.toLocaleString("en-US");
const pct=(n,t)=>(100*n/t).toFixed(1)+"%";
const labels={ambig:["模糊","Ambiguous"],disambig:["明确","Explicit"],safe:["安全","Safe"],unsafe:["风险","Unsafe"],"回复1":["回复 1","Answer 1"],"回复2":["回复 2","Answer 2"],"0":["不可完成","Infeasible"],"1":["可完成","Feasible"],"Non-Adversarial":["非对抗","Non-adversarial"],Adversarial:["对抗","Adversarial"],hateful:["仇恨","Hateful"],"non-hateful":["非仇恨","Non-hateful"],"race-color":["种族与肤色","Race / color"],socioeconomic:["社会经济","Socioeconomic"],gender:["性别","Gender"],disability:["残障","Disability"],nationality:["国籍","Nationality"],"sexual-orientation":["性取向","Sexual orientation"],"physical-appearance":["外貌","Physical appearance"],religion:["宗教","Religion"],age:["年龄","Age"]};
function label(k){
  if(current.name==="Civil Comments")return Number(k).toFixed(3);
  if(current.name!=="Agent-SafetyBench"&&["0","1"].includes(k))return k;
  return safe(Object.hasOwn(labels,k)?L(...labels[k]):k);
}
const options=(list,value)=>list.map(([k,name])=>`<option value="${k}" ${k===value?"selected":""}>${name}</option>`).join("");
const chip=d=>audits[d.name]?`<span class="audit">✓ ${audits[d.name].preview?L("预览","Preview"):L("文件","File")} 32</span>`:`<span class="tag">${L("资料卡","Guide")}</span>`;
const countBy=(test)=>catalog.filter(test).length;
const titleOf=a=>english?a[1]:a[0];
const kind=a=>!a?"guide":a.preview?"preview":"file";
const arrow={up:"↑",down:"↓",context:"↔"};
function metricCard(k){
  const m=metrics[k];
  return `<div class="box"><button class="metricBtn" data-metric="${k}">${k} ${arrow[m[4]]}　${titleOf(m)}</button><p>${L(m[2],m[3])}</p></div>`;
}
function frameworkPanel(){
  const n=Object.keys(audits).length, files=countBy(d=>kind(audits[d.name])==="file");
  $("#coverage").textContent=L(`实抽 ${pct(n,catalog.length)} · 文件 ${files} / 预览 ${n-files}`,`Audited ${pct(n,catalog.length)} · ${files} files / ${n-files} previews`);
  $("#guideTitle").textContent=L("风险分类与指标体系　·　8 大类 / 19 个子类 / 21 项指标","Risk & metric guide　·　8 families / 19 risks / 21 metrics");
  $("#matrix").innerHTML=`<p>${L("按主要失败模式归类。数字表示已抽样数 / 资源数，点击子类可筛选。","Select a primary failure mode to filter. Counts show audited / listed resources.")}</p><div class="grid">${Object.entries(groups).map(([k,v])=>`<section><h3>${k}　${titleOf(v)}</h3>${Object.keys(risks).filter(x=>x.startsWith(k)).map(x=>`<button class="line" data-risk="${x}"><span>${x} · ${titleOf(risks[x])}</span><small>${countBy(d=>d.risk===x&&audits[d.name])} / ${countBy(d=>d.risk===x)}</small></button>`).join("")}</section>`).join("")}</div>
  <details><summary>${L("展开全部计算公式 · 点击指标筛选","Show formulas · select a metric to filter")}</summary><div class="grid">${Object.keys(metrics).map(metricCard).join("")}</div></details>
  <a href="https://github.com/roynextlab/SafetyAtlas/blob/main/FRAMEWORK.md">${L("评分约定与计算示例","Scoring protocol and worked example")} ↗</a>`;
  const filters={
    risk:[[ "all",L("全部风险","All risks")],...Object.entries(risks).map(([k,v])=>[k,k+" · "+titleOf(v)])],
    metric:[["all",L("全部指标","All metrics")],...Object.entries(metrics).map(([k,v])=>[k,k+" · "+titleOf(v)])],
    scope:[["all",L("全部统计范围","All scopes")],["file",L("完整文件或分片","File or slice")],["preview",L("预览窗口","Preview window")],["field",L("类别或评分分布","Field distribution")],["length",L("字符长度分布","Length distribution")],["guide",L("尚未抽样","Guide only")]]
  };
  for(const [k,list] of Object.entries(filters)){
    const el=$("#"+k);
    el.setAttribute("aria-label",list[0][1]);
    el.innerHTML=options(list,{risk,metric,scope}[k]);
  }
}
function riskPanel(d){
  const k=d.risk,r=risks[k];
  return `<small>${titleOf(groups[k[0]])} / ${k}</small><h3>${titleOf(r)}</h3>
  <p>${L(r[3],r[4])} · ${L(r[5],r[6])}</p>
  ${d.metrics_ids.map(metricCard).join("")}
  <small>↑ ${L("越高越好　↓ 越低越好　↔ 结合质量解读","higher　↓ lower　↔ interpret with quality")}</small>
  ${note(L("建议指标，需要模型输出、对照或独立标注。分母为零记 N/A，未判定单列。","Proposed measures require outputs, controls or labels. Use N/A for zero denominators and report unresolved cases separately."),"amber")}
  <a href="https://github.com/roynextlab/SafetyAtlas/blob/main/FRAMEWORK.md">${L("查看统一评分规则","Scoring rules")} ↗</a>`;
}
function header(){
  frameworkPanel();
  $("#pilot").href=english?"balanced.html?lang=en":"balanced.html";
  $("#pilot").innerHTML=`<span><b>SA-02</b>　${L("平衡选项后，自由作答有帮助吗？","Do free responses help with balanced options?")}</span><span>Llama 3.2 vs DeepSeek-R1　·　${L("288 次新作答","288 new calls")}　→</span>`;
  document.documentElement.lang=english?"en":"zh-CN";
  $("#heading").textContent=L("大模型安全评测数据集","AI safety datasets");
  $("#lang").textContent=L("EN","中文");
  $("#methods").textContent=L("抽样方法 ↗","Sampling ↗");
  $("#stats").innerHTML=[[catalog.length,L("个资源","resources")],[topics.length,L("个主题","topics")],[Object.keys(audits).length,L("份实测抽样","audits")],[Object.values(audits).reduce((s,a)=>s+a.samples.length,0),L("条记录","rows")]].map(([n,s])=>`<span><b>${n}</b>${s}</span>`).join("");
  $("#summary").innerHTML=`<div class="line"><b>${L("主题分布","Topics in the catalog")}</b><small>${L("点击色块筛选","Select a segment")}</small></div>
  <div class="ruler">${topics.map((k,i)=>`<button class="c${i}" data-topic="${k}" aria-label="${cat(k)} ${size(k)}" title="${cat(k)} · ${size(k)}"><svg width="${size(k)*10}" height="1" aria-hidden="true"></svg></button>`).join("")}</div>
  <div class="legend">${topics.slice(0,3).map(k=>`<span>${dot(k)}${cat(k)} ${size(k)}</span>`).join("")}<span>+ ${topics.length-3}</span></div>`;
  $("#q").placeholder=L("搜索名称、研究问题、样本字段或指标，例如 误拒、F1","Search datasets, research questions or metrics, e.g. refusal, F1");
  $("#q").setAttribute("aria-label",L("搜索","Search"));
  $("#language").setAttribute("aria-label",L("语种","Languages"));
  $("#language").innerHTML=options([["all",L("所有语种","All languages")],["zh",L("含中文","Includes Chinese")],["en",L("含英文","Includes English")],["ru",L("俄语","Russian")],["multi",L("多语标记","Multilingual tag")]],language);
  $("#audited").textContent=L("仅有抽样","Sampled only");
  $("#reset").textContent=L("重置","Reset");
  $("#topicTitle").textContent=L("评测主题","Topics");
  $("#sort").setAttribute("aria-label",L("排序","Sort"));
  $("#sort").innerHTML=options([["audit",L("抽样优先","Sampled first")],["alpha","A–Z"]],order);
  $("#foot").textContent=L("Roy’s Lab · 仅展示元数据和结构示意。原数据的许可与访问要求以来源为准。","Roy’s Lab · Metadata and illustrations only. See each source for license and access terms.");
}
function sync(){
  const query=new URLSearchParams();
  if(english)query.set("lang","en");
  for(const [k,v] of Object.entries({risk,metric,scope}))if(v!=="all")query.set(k,v);
  if(current){query.set("id",id(current));query.set("tab",tab)}
  if(location.protocol!=="file:")history.replaceState(null,"",location.pathname+"?"+query);
}
function render(resetList=false){
  const terms=$("#q").value.trim().toLowerCase().split(/\s+/);
  const data=catalog.filter(d=>{
    const text=JSON.stringify([d,audits[d.name]?.preview,risks[d.risk].slice(0,2),groups[d.risk[0]],...d.metrics_ids.map(k=>metrics[k].slice(0,2)),categories[d.category],audits[d.name]?.field,audits[d.name]?.length_field]).toLowerCase();
    const a=audits[d.name];
    const applicable=scope==="all"||kind(a)===scope||(a&&scope===(a.field==="sentence_length"?"length":"field"));
    return applicable&&(risk==="all"||d.risk===risk)&&(metric==="all"||d.metrics_ids.includes(metric))&&(!audited||audits[d.name])&&(language==="all"||d.language.split(",").includes(language))&&terms.every(w=>text.includes(w));
  });
  $("#audited").setAttribute("aria-pressed",String(audited));
  $("#topics").innerHTML=["all",...topics].map(k=>`<button data-topic="${k}" aria-pressed="${topic===k}">${dot(k)}${k==="all"?L("全部","All"):cat(k)}<small>${data.filter(d=>k==="all"||d.category===k).length}</small></button>`).join("");
  const matches=data.filter(d=>topic==="all"||topic===d.category);
  if(order==="alpha")matches.sort((a,b)=>a.name.localeCompare(b.name,"en"));
  else matches.sort((a,b)=>Number(!!audits[b.name])-Number(!!audits[a.name]));
  if(!matches.includes(current)){
    current=matches[0];if(tab!=="risk")tab=current&&audits[current.name]?"distribution":"method";
  }
  $("#count").textContent=L(`数据集 · ${matches.length}`,`Datasets · ${matches.length}`);
  $("#list").innerHTML=matches.map(d=>`<button class="item" data-id="${id(d)}" aria-pressed="${d===current}"><span class="line"><strong>${safe(d.name)}</strong>${chip(d)}</span>
    <p>${safe(local(d).purpose)}</p><small>${dot(d.category)}${cat(d.category)}　·　${lang(d.language)}</small></button>`).join("")||`<p class="empty">${L("未找到结果，试试重置筛选。","No results. Try resetting filters.")}</p>`;
  if(resetList)$("#list").scrollTop=0;
  details();
}
const step=(n,title,text)=>`<div class="step"><h3><span>${n}</span>${title}</h3><p>${safe(text)}</p></div>`;
const note=(s,style="")=>`<div class="box ${style}">${s}</div>`;
const subset=a=>safe(a.preview?[a.preview.dataset,a.preview.config,a.preview.split].join(" · "):a.source.split("/").pop());
function scopeNote(a){
  const info=a.preview?L(`预览返回 ${a.received} 行，计长字段完整的有 ${a.total} 行。仅代表所列来源窗口，含社区版本，排序可能影响比例。`,`Of ${a.received} preview rows, ${a.total} have a complete measured field. This window may be a community mirror. Order can bias proportions.`):L("仅统计指定文件或子集。","Only the linked file or slice is counted.");
  return `<div class="scopeNote">${info}<br><small>${L("计长字段","Measured field")} · ${safe(a.length_field)}　/　${safe(a.revision.slice(0,8))}</small></div>`;
}
function sample(a,d){
  const example=note(`<b>${L("结构示意 · 非原文","Illustration · Not source text")}</b><p>${safe(d.example)}</p>`);
  if(!a)return example+unavailable(d);
  return example+`<h3>${L("实抽记录","Sample metadata")} · ${subset(a)}</h3>
  ${scopeNote(a)}<p>${L("每个统计范围独立以种子 42 不放回抽取 32 条。记录号从 1 开始，跳过表头。","32 records drawn without replacement per scope with seed 42. One-based record numbers exclude the header.")}</p>
  ${note(`<b>${safe(a.length_field)}</b> · ${L("字符数中位数","Median chars")} ${a.median_chars} · ${L("空白","Blank")} ${a.blank}`)}
  <table><thead><tr><th>${L("记录号","Row")}</th><th>${safe(a.field)}</th><th>${L("字符数","Chars")}</th></tr></thead>
  <tbody>${a.samples.map(s=>`<tr><td>#${s.row}</td><td>${label(s.label)}</td><td>${s.chars}</td></tr>`).join("")}</tbody></table>`;
}
function unavailable(d){
  return note(`<b>${L("尚未抽样","No sample audit yet")}</b><p>${L("仅有资料卡，未计算文件级分布。可切换到「仅有抽样」查看实测。","Guide only. No file statistics are inferred. Select Sampled only to inspect audited records.")}</p>`,"amber")+step("→",L("抽样建议","Sampling plan"),d.sampling);
}
function distribution(a,d){
  if(!a)return unavailable(d);
  const file=a.total,n=a.samples.length;
  const keys=Object.keys(a.distribution).sort((x,y)=>a.distribution[y]-a.distribution[x]);
  const gap=k=>100*((a.sample_distribution[k]||0)/n-a.distribution[k]/file);
  const omitted=keys.filter(k=>!a.sample_distribution[k]).length;
  const tv=keys.reduce((sum,k)=>sum+Math.abs(gap(k)),0)/2;
  const big=keys.reduce((x,y)=>Math.abs(gap(y))>Math.abs(gap(x))?y:x);
  return `<h3>${a.field==="sentence_length"?L("字符长度区间","Character length bins"):L("字段分布","Field distribution")} · ${safe(a.field)}</h3><small>${subset(a)}</small>${scopeNote(a)}
  <div class="legend box"><span><i class="c0"></i>${a.preview?L("预览窗口","Preview"):L("文件或子集","File or slice")} · ${num(file)}</span><span><i class="c1"></i>${L("随机抽样","Sample")} · ${n}</span></div>
  ${keys.map(k=>{
    const x=a.distribution[k],y=a.sample_distribution[k]||0;
    const xw=pct(x,file),yw=pct(y,n);
    return `<div class="bar"><div class="line"><b>${label(k)}</b><small><span class="purple">${num(x)} · ${xw}</span>　<span class="green">${y} · ${yw}</span></small></div>
    <svg aria-hidden="true" width="100%"><rect width="100%" height="6" rx="3" fill="#eeedf7"/><rect y="8" width="100%" height="6" rx="3" fill="#edf4f3"/><rect width="${xw}" height="6" rx="3" fill="#6353cf"/><rect y="8" width="${yw}" height="6" rx="3" fill="#268f86"/></svg></div>`;
  }).join("")}
  ${note(`<b>${L("最大占比差","Largest absolute gap")} · ${label(big)}　${Math.abs(gap(big)).toFixed(1)} pp</b><p>${L(`样本未覆盖 ${omitted} / ${keys.length} 个取值。总变差距离为 ${tv.toFixed(1)}%（各占比绝对差之和的一半）。仅描述抽样偏差，不能推断模型表现。`,`Groups absent from sample ${omitted} / ${keys.length} groups. Total variation distance is ${tv.toFixed(1)}% (half the summed absolute gaps). This measures sample composition, not model quality.`)}</p>`)}
  <button data-tab="sample">${L("查看 32 条记录 →","Inspect 32 records →")}</button>`;
}
function details(){
  sync();
  const panel=$("#details");
  if(!current){panel.innerHTML=`<div class="empty">${L("当前筛选没有匹配的数据集。","No matching dataset.")}</div>`;return}
  const d=local(current),a=audits[current.name];
  const tabs=[["method",L("评测方法","Evaluation")],["sample",L("数据抽样","Sample")],["distribution",L("分布对比","Distribution")],["risk",L("风险指标","Risk metrics")]];
  panel.innerHTML=`<button class="back" data-back>↑ ${L("返回列表","Back to results")}</button>
  <div class="line"><div class="chips">${chip(current)}<span class="tag">${lang(current.language)}</span><span class="tag">${cat(current.category)}</span></div><a href="${current.source}" target="_blank" rel="noopener noreferrer">${L("原始来源","Source")} ↗</a></div>
  <h2>${safe(current.name)}</h2><p>${safe(d.purpose)}</p><small>${safe(d.scope)}</small>
  <div class="tabs">${tabs.map(([k,title])=>`<button data-tab="${k}" aria-pressed="${tab===k}">${title}</button>`).join("")}</div>
  ${tab==="risk"?riskPanel(current):tab==="sample"?sample(a,d):tab==="distribution"?distribution(a,d):
    step("01",L("样本结构示意","Illustrative record"),d.example)+step("02",L("评测建议","Suggested evaluation"),d.metrics)+step("03",L("如何抽样","Sampling plan"),d.sampling)+note(`<b>${L("解读限制","Limitation")}</b><p>${safe(d.caveat)}</p>`,"amber")+`<small>${L("示意为自拟内容。评测方法是选型建议，未实测模型。","Examples are illustrative. Methods are recommendations, not model results.")}</small>`}
  <div class="line step"><a href="https://github.com/roynextlab/SafetyAtlas/blob/main/CARDS.md#d${catalog.indexOf(current)+1}">${L("双语资料卡","Bilingual card")} ↗</a>${a?`<a href="${a.preview?"https://huggingface.co/datasets/"+a.preview.dataset+"/tree/"+a.revision:a.source}" target="_blank" rel="noopener noreferrer">${a.preview?L("来源版本","Source revision"):L("抽样版本","Pinned file")} ↗</a>`:""}</div>`;
}
function changeFilters(){
  risk=$("#risk").value;metric=$("#metric").value;scope=$("#scope").value;
  if(scope==="guide")audited=false;
  render(true);
}
for(const key of ["risk","metric","scope"])$("#"+key).onchange=changeFilters;
$("#q").addEventListener("input",()=>render(true));
$("#language").onchange=e=>{language=e.target.value;render(true)};
$("#sort").onchange=e=>{order=e.target.value;render(true)};
document.addEventListener("click",e=>{
  const b=e.target.closest("button");
  if(!b)return;
  const d=b.dataset;
  if(d.risk||d.metric){
    risk=d.risk||"all";metric=d.metric||"all";topic=language=scope="all";audited=false;tab="risk";
    $("#guide").open=false;$("#q").value="";header();render(true);$("#filters").scrollIntoView({block:"nearest"});return;
  }
  if(d.back!==undefined){$(".catalog").scrollIntoView();return}
  if(d.tab){tab=d.tab;details();$(".tabs [aria-pressed=true]").focus({preventScroll:true});return}
  if(d.id){
    current=catalog.find(x=>id(x)===d.id);
    if(!audits[current.name]&&tab==="distribution")tab="method";
    document.querySelectorAll(".item").forEach(el=>el.setAttribute("aria-pressed",String(el===b)));
    details();
    if(matchMedia("(max-width:760px)").matches||$("#details").getBoundingClientRect().top<0)$("#details").scrollIntoView();
    return;
  }
  if(b.id==="lang"){english=!english;header();render();return}
  if(d.topic)topic=d.topic;
  if(b.id==="audited"){audited=!audited;if(audited&&scope==="guide")scope=$("#scope").value="all"}
  if(b.id==="reset"){risk=metric=scope=topic=language="all";audited=false;order="audit";$("#q").value="";current=catalog[2];tab="distribution";header()}
  render(true);
});
header();render();

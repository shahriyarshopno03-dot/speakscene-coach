const {readFileSync,existsSync}=require("node:fs");
const assert=require("node:assert/strict");
const vm=require("node:vm");
const path=require("node:path");
const read=p=>readFileSync(path.join(__dirname,p),"utf8");
const html=read("index.html"), app=read("app.js"), api=read("api/verify.js");
const tests=[];
function test(name,fn){tests.push([name,fn])}
test("all four source pictures are present",()=>{for(const id of ["park","street","art","camp"]){assert(existsSync(path.join(__dirname,"assets",id+".webp")));assert(html.includes("/assets/"+id+".webp"))}});
test("inline and standalone app code match and parse",()=>{assert(html.includes(app.trim()));new vm.Script(app);new vm.Script(api)});
test("projector score is gated on a usable online result",()=>assert.match(app,/\["unavailable","unclear"\]\.includes\(checked\.verdict\)/));
test("teacher and voice modules expose a non-scoring quick check",()=>assert.equal((html.match(/data-action="quick-check"/g)||[]).length,2));
test("verified XP needs meaning and grammar pass",()=>assert.match(app,/data\.verdict==="correct"&&data\.meaning_ok===true&&data\.grammar_ok===true/));
test("skip result when learner changes answer or target",()=>assert.match(app,/if\(context\(\)!==submitted\)return null/));
const rulesStart=app.indexOf("function checkSpeech(text,full=false)");
const rulesEnd=app.indexOf("let micSession=",rulesStart);
const scope={};vm.createContext(scope);vm.runInContext(app.slice(rulesStart,rulesEnd),scope);
const local=(said,target,img="park")=>scope.localPractice(said,target,img,scope.checkSpeech(said));
const target="Laura is riding a pink bicycle.";
test("quick check accepts cycling paraphrase and does not emit an AI verdict",()=>{const r=local("Laura is cycling.",target);assert.match(r.title,/known phrase matches/);assert(!r.verdict);assert.match(r.message,/XP/)});
test("quick check accepts a contraction",()=>assert.match(local("Laura's cycling.",target).title,/known phrase matches/));
test("quick check catches missing singular auxiliary",()=>assert.match(local("Laura riding a bike.",target).title,/Missing IS/));
test("quick check catches wrong plural auxiliary",()=>assert.match(local("Tom and Nia is sitting on a mat.", "Tom and Nia are sitting on a mat.").title,/Use ARE/));
test("quick check catches his/her mix-up",()=>assert.match(local("Rosie is walking his grey dog.", "Rosie is walking with her grey dog.").title,/HER \/ HIS/));
test("quick check catches above versus on",()=>assert.match(local("Tom and Nia are sitting above a mat.", "Tom and Nia are sitting on a mat.").title,/preposition/));
test("quick check catches coffee phrasing",()=>assert.match(local("He is taking a coffee.", "He is drinking coffee.").title,/coffee phrase/));
test("quick check never accepts a negated or unrelated sentence",()=>{for(const s of ["Laura is not riding a bicycle","I want to eat pizza","Jim is cycling","Laura is cycling and all the sky is red","Laura is cycling?"])assert.doesNotMatch(local(s,target).title,/known phrase matches/)});
test("quick check does not pretend to know an uncovered image",()=>assert.doesNotMatch(local("Laura is cycling",target,"camp").title,/known phrase matches/));
const sample={verdict:"correct",meaning_match:100,confidence:.95,meaning_ok:true,grammar_ok:true,recognized_intent:"cycling",coach_reply_bn:"ঠিক",one_tip_bn:"",corrections:[],natural_alternatives:[],coverage_missing:[]};
const gen=x=>({ok:true,json:async()=>({candidates:[{content:{parts:[{text:JSON.stringify(x)}]}}]})});
const chat=x=>({ok:true,json:async()=>({choices:[{message:{content:JSON.stringify(x)}}]})});
const fail=status=>({ok:false,status});
async function call(env,responses){
 const calls=[],module={};const fetch=async(url)=>{calls.push(url.includes("groq")?"groq":url.includes("generateContent")?"gemini-generate":"gemini-interactions");return responses.shift()||fail(503)};
 const sandbox={module,process:{env},fetch,setTimeout,clearTimeout,AbortController,console};vm.runInNewContext(api,sandbox);
 const res={setHeader(){},end(v){this.body=JSON.parse(v)}};
 await module.exports({method:"POST",headers:{},body:{mode:"teacher",target,transcript:"Laura is cycling."}},res);
 return {status:res.statusCode,body:res.body,calls};
}
test("configured Groq is first and terminates a successful route",async()=>{const r=await call({GROQ_API_KEY:"fake",GEMINI_API_KEY:"fake"},[chat(sample)]);assert.deepEqual(r.calls,["groq"]);assert.equal(r.body.verdict,"correct")});
test("Groq outage falls back to Gemini",async()=>{const r=await call({GROQ_API_KEY:"fake",GEMINI_API_KEY:"fake"},[fail(503),gen(sample)]);assert.deepEqual(r.calls,["groq","gemini-generate"]);assert.equal(r.body.verdict,"correct")});
test("all upstreams unavailable never emits a grade",async()=>{const r=await call({GROQ_API_KEY:"fake",GEMINI_API_KEY:"fake"},[]);assert.equal(r.status,503);assert(!r.body.verdict)});
test("invalid provider shape falls back rather than assigning a grade",async()=>{const r=await call({GROQ_API_KEY:"fake",GEMINI_API_KEY:"fake"},[chat({...sample,confidence:"1"}),gen(sample)]);assert.equal(r.body.checkedBy,"gemini")});
test("meaning or grammar failure never returns correct",async()=>{for(const flags of [{meaning_ok:false},{grammar_ok:false},{confidence:.6}]){const r=await call({GROQ_API_KEY:"fake"},[chat({...sample,...flags})]);assert.equal(r.body.verdict,"partly_correct")}});
test("no key means unavailable, not a dummy pass",async()=>{const r=await call({},[]);assert.equal(r.status,503);assert.equal(r.body.code,"PROVIDER_NOT_CONFIGURED");assert(!r.body.verdict)});
(async()=>{let passes=0;for(const [name,fn] of tests){try{await fn();console.log("PASS",name);passes++}catch(e){console.error("FAIL",name,e.message)}}console.log(`QA: ${passes}/${tests.length}`);if(passes!==tests.length)process.exitCode=1})()

from pathlib import Path
p=Path('/mnt/data/speakscene_assets/app.html')
s=p.read_text()

def rep(old,new,label):
    global s
    if old not in s:
        raise SystemExit(f'MISSING PATCH TARGET: {label}')
    s=s.replace(old,new,1)
    print('patched',label)

# Keep the original classroom images at their uploaded 1536px dimensions.
for a,b in [('/assets/park.avif','/assets/park.jpg'),('/assets/street.avif','/assets/street.jpg'),('/assets/art.avif','/assets/art.jpg'),('/assets/camp.avif','/assets/camp.jpg')]:
    s=s.replace(a,b)

# Add premium visual system, three selectable themes, non-blinking feedback and teacher simulation layouts.
css=r'''
/* SpeakScene v2: premium, low-distraction visual system */
.theme-select{max-width:150px;min-width:116px;padding:8px 10px;font-size:11px}
.image-thumb{background:#0b1013}
.image-thumb img{object-fit:contain;background:#0b1013}
.image-stage{background:#090d10}
.image-stage img{width:100%;height:auto;max-height:none;object-fit:contain;image-rendering:auto}
.projector-stage img{max-width:100%;max-height:calc(100vh - 115px);width:auto;height:auto;object-fit:contain;image-rendering:auto}
.feedback-item.loading{border-color:#476b88;background:#14232e;color:#c8eaff}
.feedback-item.neutral{border-color:#46535b;background:#20272d;color:#dce5e8}
.feedback-item.good{box-shadow:inset 3px 0 #8edb74}
.feedback-item.warn{box-shadow:inset 3px 0 #ffbd75}
.verify-status{min-height:22px;margin:8px 0 0;color:var(--muted);font-size:11px;text-align:center}
.spinner{width:13px;height:13px;display:inline-block;vertical-align:-2px;border:2px solid currentColor;border-right-color:transparent;border-radius:50%;animation:spin .8s linear infinite;margin-right:7px}
@keyframes spin{to{transform:rotate(360deg)}}
.teacher-grid{display:grid;grid-template-columns:minmax(0,1.12fr) minmax(320px,.88fr);gap:16px;align-items:start}
.teacher-image-stage{max-height:65vh;display:grid;place-items:center}
.teacher-image-stage img{max-height:65vh;width:100%;object-fit:contain}
.teacher-question{padding:18px;border-radius:18px;background:linear-gradient(135deg,rgba(183,243,106,.13),rgba(88,217,255,.08));border:1px solid var(--line);font-size:clamp(18px,2vw,24px);font-weight:850;line-height:1.35;margin:12px 0}
.teacher-hint{background:var(--panel2);border:1px solid var(--line);padding:12px 14px;border-radius:13px;color:var(--muted);font-size:12px;margin:10px 0}
.teacher-progress{height:7px;border-radius:99px;background:var(--panel2);overflow:hidden;margin:12px 0 6px}
.teacher-progress span{display:block;height:100%;border-radius:99px;background:linear-gradient(90deg,var(--lime),var(--blue));transition:width .3s}
.teacher-step-meta{display:flex;justify-content:space-between;color:var(--muted);font-size:10px}
.teacher-actions{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;margin-top:12px}
.teacher-verified{border-color:#4c693b;background:#1e2a21;color:#d9f4c1}
.teacher-prompt-label{font-size:10px;text-transform:uppercase;letter-spacing:1.5px;color:var(--lime);font-weight:900}
.key-rule{display:flex;gap:8px;align-items:center;padding:9px 11px;border-radius:12px;background:var(--panel2);font-size:11px;color:var(--muted);margin-top:8px}
.key-rule b{color:var(--ink)}
body[data-theme="paper"]{--bg:#f2efe7;--panel:#fffdf8;--panel2:#eee9de;--line:#d9d2c5;--ink:#202b28;--muted:#65716b;--lime:#39785d;--lime2:#2c664e;--purple:#75649e;--blue:#247c99;--pink:#b45c78;--orange:#ad6b2e;--red:#b84d50;--shadow:0 18px 48px rgba(40,52,44,.11);background:radial-gradient(circle at 80% -10%,rgba(117,100,158,.10),transparent 32%),radial-gradient(circle at 10% 0%,rgba(57,120,93,.10),transparent 26%),var(--bg);color:var(--ink)}
body[data-theme="paper"] .sidebar,body[data-theme="paper"] .mobile-nav{background:rgba(250,248,241,.94);border-color:var(--line)}
body[data-theme="paper"] .nav button,body[data-theme="paper"] .crumb,body[data-theme="paper"] .topbar .pill{color:var(--muted)}
body[data-theme="paper"] .panel,body[data-theme="paper"] .stat,body[data-theme="paper"] .image-card,body[data-theme="paper"] .modal{background:var(--panel);border-color:var(--line);color:var(--ink)}
body[data-theme="paper"] .hero-main{background:linear-gradient(125deg,#e1eee5,#f7f0e2 58%,#e9e3f2);border-color:#d0dacd}
body[data-theme="paper"] .hero-main p,body[data-theme="paper"] .hero-side p{color:#596a61}
body[data-theme="paper"] .hero h1,body[data-theme="paper"] .hero-side h3{color:#20352d}
body[data-theme="paper"] .hero-side{background:linear-gradient(145deg,#e9e3f2,#e6eee6);border-color:#d3d2d8}
body[data-theme="paper"] .hero-side .mini-title{color:#75649e}
body[data-theme="paper"] .select,body[data-theme="paper"] .text-fallback,body[data-theme="paper"] .live-caption,body[data-theme="paper"] .starter,body[data-theme="paper"] .word,body[data-theme="paper"] .check-row,body[data-theme="paper"] .assignment-nav button,body[data-theme="paper"] .feedback-item,body[data-theme="paper"] .score-item{background:#f5f2ea;color:#26352f;border-color:#d9d2c5}
body[data-theme="paper"] .btn-secondary{background:#e5e9e1;color:#26352f;border-color:#cbd5ca}
body[data-theme="paper"] .btn-ghost{color:#344b41;border-color:#cbd5ca}
body[data-theme="paper"] .image-stage{background:#e8e6de;border-color:#cbd5ca}
body[data-theme="paper"] .image-thumb,body[data-theme="paper"] .image-thumb img{background:#e8e6de}
body[data-theme="paper"] .mic-button{color:#fff}
body[data-theme="paper"] .feedback-item.good{background:#e6f2e6;color:#245235;border-color:#b7d4b8}
body[data-theme="paper"] .feedback-item.warn{background:#fff0dc;color:#744718;border-color:#e8c99b}
body[data-theme="ocean"]{--bg:#06151d;--panel:#0d222c;--panel2:#12313d;--line:#214653;--ink:#effaff;--muted:#91aeb8;--lime:#67e6d0;--lime2:#39bfae;--purple:#b4a3ff;--blue:#78dfff;--pink:#ff9ebd;--orange:#ffc17a;--red:#ff808c;--shadow:0 18px 48px rgba(0,0,0,.34);background:radial-gradient(circle at 78% -10%,rgba(120,223,255,.13),transparent 32%),radial-gradient(circle at 10% 0%,rgba(103,230,208,.09),transparent 27%),var(--bg);color:var(--ink)}
body[data-theme="ocean"] .sidebar,body[data-theme="ocean"] .mobile-nav{background:rgba(5,22,30,.94);border-color:var(--line)}
body[data-theme="ocean"] .panel,body[data-theme="ocean"] .stat,body[data-theme="ocean"] .image-card,body[data-theme="ocean"] .modal{background:linear-gradient(145deg,#102a35,#0b1c25);border-color:var(--line)}
body[data-theme="ocean"] .hero-main{background:linear-gradient(125deg,#0e3a42,#122d43 58%,#25234a);border-color:#285a63}
body[data-theme="ocean"] .hero-side{background:linear-gradient(145deg,#183b50,#142431);border-color:#2d5969}
body[data-theme="ocean"] .hero-side .mini-title{color:var(--blue)}
body[data-theme="ocean"] .select,body[data-theme="ocean"] .text-fallback,body[data-theme="ocean"] .live-caption,body[data-theme="ocean"] .starter,body[data-theme="ocean"] .word,body[data-theme="ocean"] .check-row,body[data-theme="ocean"] .assignment-nav button,body[data-theme="ocean"] .feedback-item,body[data-theme="ocean"] .score-item{background:#0a1b24;color:var(--ink);border-color:#214653}
body[data-theme="ocean"] .btn-secondary{background:#17404b;color:#effaff;border-color:#2a6673}
body[data-theme="ocean"] .btn-ghost{color:#d2eff5;border-color:#28505c}
body[data-theme="ocean"] .image-stage,body[data-theme="ocean"] .image-thumb,body[data-theme="ocean"] .image-thumb img{background:#06151d;border-color:#214653}
body[data-theme="ocean"] .feedback-item.good{background:#0d302b;color:#c8fff1;border-color:#267d70}
body[data-theme="ocean"] .feedback-item.warn{background:#33291f;color:#ffe0b8;border-color:#795b37}
@media(max-width:900px){.teacher-grid{grid-template-columns:1fr}}
@media(max-width:720px){.mobile-nav{grid-template-columns:repeat(5,minmax(0,1fr));gap:2px;padding-left:4px;padding-right:4px}.mobile-nav button{font-size:8px;padding:7px 1px}.mobile-nav button span{font-size:16px}.theme-select{max-width:118px;min-width:100px}.teacher-question{font-size:18px}.teacher-image-stage{max-height:none}}
@media(prefers-reduced-motion:reduce){.spinner{animation:none}.mic-button.listening{animation:none}}
'''
rep('</style>',css+'\n</style>','premium css and themes')

# Update navigation and top bar.
rep('function navItems(){return [{id:"home",icon:"⌂",label:"My practice"},{id:"studio",icon:"✦",label:"Learning studio"},{id:"practice",icon:"◉",label:"Voice practice"},{id:"assignment",icon:"▤",label:"Assignment folder"}]}',
'''function navItems(){return [{id:"home",icon:"⌂",label:"My practice"},{id:"studio",icon:"✦",label:"Learning studio"},{id:"practice",icon:"◉",label:"Voice practice"},{id:"teacher",icon:"♧",label:"Ma'am mock"},{id:"assignment",icon:"▤",label:"Assignment folder"}]}''','five-tab navigation')
rep('function topbar(){return `<div class="topbar"><div class="crumb">SpeakScene <span style="color:#64717a">/</span> <b>${({home:"My practice",studio:"Learning studio",practice:"Voice practice",assignment:"Assignment folder"})[state.tab]}</b></div><div class="top-actions"><span class="pill hide-mobile"><i class="dot"></i> Saved on this device</span><span class="pill">✦ ${state.xp} XP</span><button class="icon-btn" data-action="companion" title="Phone + laptop sync">⌁</button></div></div>`}',
'''function topbar(){return `<div class="topbar"><div class="crumb">SpeakScene <span style="color:#64717a">/</span> <b>${({home:"My practice",studio:"Learning studio",practice:"Voice practice",teacher:"Ma'am mock",assignment:"Assignment folder"})[state.tab]}</b></div><div class="top-actions"><span class="pill hide-mobile"><i class="dot"></i> Saved on this device</span><select class="select theme-select" id="theme-select" aria-label="Choose theme"><option value="midnight" ${state.theme==="midnight"?"selected":""}>Midnight</option><option value="paper" ${state.theme==="paper"?"selected":""}>Warm Paper</option><option value="ocean" ${state.theme==="ocean"?"selected":""}>Ocean Glass</option></select><span class="pill">✦ ${state.xp} XP</span><button class="icon-btn" data-action="companion" title="Phone + laptop sync">⌁</button></div></div>`}''','theme picker in topbar')

# Extend app state.
rep('let state={tab:"home",image:0,pin:"tina",sentence:"simple",filter:"all",xp:0,streak:0,mastery:{},checks:{},practiceFull:false,transcript:"",interim:"",feedback:[],listening:false,toast:"",projector:false,projectorStart:0,projectorSeconds:0,freezePin:null,score:null,assignmentImage:"street",companionRole:null,roomCode:"",roomStatus:"Not connected",lastDate:""};',
'''let state={tab:"home",image:0,pin:"tina",sentence:"simple",filter:"all",xp:0,streak:0,mastery:{},checks:{},awardedKeys:[],theme:"midnight",practiceFull:false,transcript:"",interim:"",feedback:[],listening:false,verifying:false,lastVerification:null,toast:"",projector:false,projectorStart:0,projectorSeconds:0,freezePin:null,score:null,assignmentImage:"street",teacherStepIndex:0,teacherStepVerified:false,teacherDone:0,companionRole:null,roomCode:"",roomStatus:"Not connected",lastDate:""};''','expanded state')

# Progress storage.
rep('function loadProgress(){try{const p=JSON.parse(localStorage.getItem("speakscene-progress")||"{}");state.xp=p.xp||0;state.streak=p.streak||0;state.mastery=p.mastery||{};state.checks=p.checks||{};state.lastDate=p.lastDate||"";if(state.lastDate!==today()){const yesterday=new Date(Date.now()-86400000).toISOString().slice(0,10);state.streak=state.lastDate===yesterday?state.streak:0;}}catch(e){}}',
'''function loadProgress(){try{const p=JSON.parse(localStorage.getItem("speakscene-progress")||"{}");state.xp=p.xp||0;state.streak=p.streak||0;state.mastery=p.mastery||{};state.checks=p.checks||{};state.awardedKeys=p.awardedKeys||[];state.lastDate=p.lastDate||"";state.theme=localStorage.getItem("speakscene-theme")||"midnight";if(state.lastDate!==today()){const yesterday=new Date(Date.now()-86400000).toISOString().slice(0,10);state.streak=state.lastDate===yesterday?state.streak:0;}}catch(e){state.theme="midnight";}}''','progress load')
rep('function saveProgress(){localStorage.setItem("speakscene-progress",JSON.stringify({xp:state.xp,streak:state.streak,mastery:state.mastery,checks:state.checks,lastDate:state.lastDate}));}',
'''function saveProgress(){localStorage.setItem("speakscene-progress",JSON.stringify({xp:state.xp,streak:state.streak,mastery:state.mastery,checks:state.checks,awardedKeys:state.awardedKeys,lastDate:state.lastDate}));}''','progress save')

# Add teacher flows after assignment data.
marker='};\nlet state={tab:"home"'
teacher=r'''};
const TEACHER_FLOWS={
 park:[
  {id:"opening",question:"Good morning. Please start your presentation. What can you see in this picture?",hint:"শুরুতে greeting দাও, তারপর ছবিটা কী নিয়ে সেটা বলো।",expected:"A short greeting and an opening that identifies the picture as a public park or says what the student can see.",pinId:null},
  {id:"laura",question:"What is Laura doing?",hint:"একজন মানুষ। তাই is + verb-ing মনে রাখবে।",expected:"Laura is riding a bicycle, preferably the pink bicycle. Accept natural paraphrases such as cycling or riding her bike.",pinId:"laura"},
  {id:"pair",question:"What are Jim and Beth doing?",hint:"দুইজন মানুষ। তাই are ব্যবহার করবে।",expected:"Jim and Beth are talking or standing together near a bench. The key is plural subject with are.",pinId:"jim"},
  {id:"mat",question:"Where are Tom and Nia sitting?",hint:"Mat / carpet-এর উপর বসে আছে। Preposition হলো ON।",expected:"Tom and Nia are sitting on a mat, carpet, blanket or rug near their dog. Do not say above a mat.",pinId:"tomnia"},
  {id:"rosie",question:"Who is Rosie walking with?",hint:"Rosie মেয়ে। Her grey dog বলতে হবে, his নয়।",expected:"Rosie is walking with her grey dog and may be holding its leash. Use her, not his, for Rosie.",pinId:"rosie"},
  {id:"sarah",question:"What is Sarah doing?",hint:"Sarah bench-এ বসে বই পড়ছে। She / her ব্যবহার করবে।",expected:"Sarah is sitting on a bench and reading a book. Use she or her for Sarah.",pinId:"sarah"},
  {id:"background",question:"What can you see in the background?",hint:"শুধু মানুষ নয়। গাছ, pond, ducks, fountain, lamp post, tall buildings-ও বলবে।",expected:"Mention several visible background details: tall buildings behind trees, green trees, pond with ducks, central fountain, lampposts, flowers or bushes. Accept different ordering and natural paraphrases.",pinId:"buildings"},
  {id:"weather",question:"What is the sky like, and what is the weather like?",hint:"আকাশ light blue। দিনটা sunny। ছবি থেকে exact morning/afternoon নিশ্চিত না হলে জোর করে বলবে না।",expected:"The sky is light blue or sky blue and the day is bright or sunny. Do not require a precise morning or afternoon claim because the image only clearly supports daytime/sunny weather.",pinId:"sky"},
  {id:"ending",question:"Please finish your presentation in one or two sentences.",hint:"শেষে Overall... বলে ছবির main idea বলো।",expected:"A brief conclusion about people enjoying a peaceful day in the park, followed by a natural ending such as Thank you.",pinId:null}
 ],
 street:[
  {id:"opening",question:"Please introduce this picture. What kind of place can you see?",hint:"ছবির main scene বলো। Busy street / town scene।",expected:"A short opening identifying a busy street or town scene.",pinId:null},
  {id:"school",question:"What can you see on the left side?",hint:"St. Mary's School আর grocery shop খেয়াল করো।",expected:"St. Mary's School and a grocery shop are visible on the left side.",pinId:"school"},
  {id:"traffic",question:"What vehicles can you see on the road?",hint:"Bus, cars, train, bicycle, airplane।",expected:"Describe some visible vehicles such as a yellow bus, cars, train, bicycle and airplane. Accept any accurate subset.",pinId:"bus"},
  {id:"guard",question:"What is the crossing guard doing?",hint:"Yellow uniform পরা guard zebra crossing-এর পাশে দাঁড়িয়ে আছে।",expected:"A crossing guard is standing near the zebra crossing and helping or guiding children.",pinId:"crossing"},
  {id:"children",question:"What are the school children doing?",hint:"অনেক শিশু একসাথে। Plural হলে are।",expected:"Many school children are standing or walking together, some wearing yellow shirts.",pinId:"children"},
  {id:"background",question:"What can you see in the background?",hint:"School, buildings, train, trees, sky।",expected:"Mention visible background features such as school, buildings, train, trees or sky.",pinId:"train"},
  {id:"ending",question:"Please finish your description.",hint:"Overall... দিয়ে শেষ করো।",expected:"A short conclusion that the street is busy with people and vehicles.",pinId:null}
 ],
 art:[
  {id:"opening",question:"Please introduce this picture. Where are the people?",hint:"এটি একটি art classroom।",expected:"A short opening identifying an art classroom or art lesson.",pinId:null},
  {id:"teacher",question:"What is the teacher doing?",hint:"Teacher right side-এ দাঁড়িয়ে আছেন, হাতে book/folder।",expected:"A teacher is standing near the whiteboard and holding books or a folder.",pinId:"teacher"},
  {id:"students",question:"What are the students doing?",hint:"একজন নয়, অনেক students। তাই are + verb-ing।",expected:"Students are painting, drawing, cutting paper or doing art activities at the table.",pinId:"students"},
  {id:"tools",question:"What can you see on the table?",hint:"Scissors, glue, ruler, paper, colours।",expected:"Art tools such as scissors, glue, ruler, paper, pencils, books or colours are on the table.",pinId:"table"},
  {id:"room",question:"What can you see around the classroom?",hint:"Window, whiteboard, clock, flag, sink।",expected:"Mention visible classroom features such as windows, whiteboard, clock, flag, sink or wall decorations.",pinId:"board"},
  {id:"ending",question:"Please finish your presentation.",hint:"Overall... দিয়ে classroom সম্পর্কে বলো।",expected:"A short conclusion that the classroom is active, colourful or creative.",pinId:null}
 ],
 camp:[
  {id:"opening",question:"Please introduce this funny picture. What is happening?",hint:"এটি একটি funny night camping scene।",expected:"A short opening identifying a funny or unusual night camping scene.",pinId:null},
  {id:"night",question:"What can you see in the night sky?",hint:"Moon, stars, dark blue sky।",expected:"The moon and stars are visible in the night sky.",pinId:"moon"},
  {id:"tent",question:"What can you see near the tent?",hint:"Yellow tent এবং sleeping camper খেয়াল করো।",expected:"A large yellow tent is in the middle of the campsite and a person is sleeping in or on it.",pinId:"tent"},
  {id:"animals",question:"Tell me about the unusual animals in this picture.",hint:"Bear, owl with phone, giraffe in the van, horned animal।",expected:"Mention one or more unusual animals: a bear at the picnic table, an owl holding a phone, a giraffe looking out of a van, or a funny horned animal.",pinId:"giraffe"},
  {id:"activities",question:"What funny activities can you see?",hint:"Clown, kangaroo skateboard, fishing, relaxing woman।",expected:"Mention one or more visible activities such as a clown riding a unicycle, a kangaroo riding a skateboard, a girl fishing, or a woman relaxing.",pinId:"clown"},
  {id:"ending",question:"Which detail is the funniest? Please finish your presentation.",hint:"নিজের পছন্দের funny detail বলো, তারপর Overall... দিয়ে শেষ করো।",expected:"Identify one funny detail from the image and give a short natural conclusion.",pinId:null}
 ]
};
let state={tab:"home"'''
rep(marker,teacher,'Ma\'am teacher flow data')

# Replace practice module with stable DOM targets and a real verification button.
start=s.index('function renderPractice(){')
end=s.index('\nfunction renderAssignment(){',start)
new_practice=r'''function feedbackMarkup(){
 if(state.verifying)return `<div class="feedback-item loading"><strong><span class="spinner"></span>Ma'am is checking your sentence…</strong>Meaning, grammar and the picture are being compared. Wait a moment.</div>`;
 const v=state.lastVerification;
 let html='';
 if(v&&v.verdict){
  const pass=v.verdict==="correct"&&v.meaning_ok===true&&v.grammar_ok===true&&(Number(v.meaning_match)||0)>=80&&(Number(v.confidence)||0)>=0.72;
  const cls=pass?'good':(v.verdict==="unavailable"?'neutral':'warn');
  const title=pass?'Right · meaning and grammar match':v.verdict==="unavailable"?'AI checker is not connected':v.verdict==="unclear"?'Not enough evidence yet':(v.meaning_ok?'Meaning is close, but needs a fix':'Needs Fix · meaning or grammar mismatch');
  html+=`<div class="feedback-item ${cls}"><strong>${esc(title)}</strong>${esc(v.coach_reply_bn||v.message||'The sentence has been checked.')}${v.recognized_intent?`<div style="margin-top:5px"><b>আমি যা বুঝেছি:</b> ${esc(v.recognized_intent)}</div>`:''}<div class="small" style="margin-top:6px">Meaning match: ${Math.max(0,Math.min(100,Number(v.meaning_match)||0))}% · Confidence: ${Math.round((Number(v.confidence)||0)*100)}%</div></div>`;
  (v.corrections||[]).forEach(c=>{html+=`<div class="feedback-item warn"><strong>${esc(c.type||'Correction')}</strong>${esc(c.why_bn||'')} ${c.better?`<div style="margin-top:4px"><b>Better:</b> ${esc(c.better)}</div>`:''}</div>`});
  (v.natural_alternatives||[]).slice(0,2).forEach(a=>{html+=`<div class="feedback-item neutral"><strong>Another natural way</strong>${esc(a)}</div>`});
  if(v.one_tip_bn)html+=`<div class="helper"><div>💡</div><div><b>Next small step</b><p>${esc(v.one_tip_bn)}</p></div></div>`;
 }
 (state.feedback||[]).forEach(i=>{html+=`<div class="feedback-item ${i.kind}"><strong>${esc(i.title)}</strong>${esc(i.message)}</div>`});
 if(!html)html=`<div class="feedback-item neutral"><strong>Ready when you are</strong>একটি sentence বলো। তারপর Verify চাপো। AI checker নিশ্চিত না হওয়া পর্যন্ত Right বা XP দেওয়া হবে না।</div>`;
 return html;
}
function renderPractice(){const im=currentImage(),pin=currentPin();const target=state.practiceFull?"Full picture practice":pin.name;return `<section class="view"><div class="section-head" style="margin-top:0"><div><span class="eyebrow">Module 02 · Live voice practice</span><h2>Speak. Verify. Improve.</h2><p>তুমি নিজের ভাষায় বলবে। Exact sentence মুখস্থ করতে হবে না। Meaning ও grammar আলাদা করে check হবে.</p></div><button class="btn btn-secondary btn-small" data-action="projector">🙈 No-look mode</button></div><div class="practice-controls"><select class="select" id="practice-image">${IMAGES.map((x,i)=>`<option value="${i}" ${state.image===i?"selected":""}>${x.short}</option>`).join("")}</select><select class="select" id="practice-pin"><option value="all" ${state.practiceFull?"selected":""}>Full picture practice</option>${im.pins.map(p=>`<option value="${p.id}" ${!state.practiceFull&&state.pin===p.id?"selected":""}>${p.name}</option>`).join("")}</select><button class="btn btn-ghost btn-small" data-action="companion">⌁ Phone + laptop sync</button></div><div class="practice-layout"><div class="panel"><div class="image-stage"><img src="${im.src}" alt="${im.name}" fetchpriority="high" decoding="async">${!state.practiceFull&&pin?`<button class="pin active" style="left:${pin.x}%;top:${pin.y}%" data-pin="${pin.id}">•</button>`:""}</div><div class="divider"></div><div class="eyebrow">Your speaking target</div><h3>${esc(target)}</h3><p>${state.practiceFull?"Describe the scene in your own words. Include people, actions, sky, weather and background.":esc(pin.simple)}</p><div class="actions-row"><button class="btn btn-secondary btn-small" data-action="speak-line" data-rate=".75">◖ Hear slowly</button><button class="btn btn-secondary btn-small" data-action="speak-line" data-rate="1">▶ Hear normally</button></div><div class="key-rule"><b>Remember:</b> one person = is · two or more = are · female = she/her · sitting on a mat</div></div><div class="panel"><div class="mic-zone"><button class="mic-button ${state.listening?"listening":""}" id="mic-button" data-action="toggle-mic" aria-label="Start or stop speaking">${state.listening?"■":"🎙"}</button><h3 id="mic-title">${state.listening?"I'm listening…":"Tap to speak"}</h3><p id="mic-desc">${state.listening?"Speak naturally. You can pause and continue.":"Press the button and describe the picture in your own words."}</p><div class="live-caption" aria-live="polite"><small>Live transcript · English</small><p id="live-transcript">${esc(state.transcript||"Your words will appear here…")} <span class="interim" id="live-interim">${esc(state.interim)}</span></p></div><div class="actions-row" style="justify-content:center"><button class="btn btn-primary btn-small" id="verify-button" data-action="check-text" ${state.verifying?"disabled":""}>${state.verifying?"Checking…":"Verify my meaning + grammar"}</button><button class="btn btn-ghost btn-small" data-action="clear-transcript">Clear & retry</button></div><div id="verify-status" class="verify-status">${state.lastVerification?"Last check is shown below.":"No score is given until verification finishes."}</div><textarea class="text-fallback" id="manual-text" placeholder="Mic not working? Type what you wanted to say, then verify." aria-label="Type your sentence">${esc(state.transcript)}</textarea><div class="small" style="margin-top:7px">If your browser does not support live speech recognition or microphone permission is blocked, type here. Browser speech recognition may use an online speech service. Audio is not stored by SpeakScene.</div></div><div class="divider"></div><div class="eyebrow">Ma'am-style feedback</div><div class="feedback-list" id="feedback-list">${feedbackMarkup()}</div></div></div></section>`}
'''
s=s[:start]+new_practice+s[end:]
print('patched practice module')

# Add Ma'am mock rehearsal view before assignment renderer.
insert=r'''
function teacherSteps(){return TEACHER_FLOWS[currentImage().id]||TEACHER_FLOWS.park}
function currentTeacherStep(){const steps=teacherSteps();return steps[Math.min(state.teacherStepIndex,steps.length-1)]}
function renderTeacher(){const im=currentImage(),steps=teacherSteps(),step=currentTeacherStep(),pin=step.pinId?im.pins.find(p=>p.id===step.pinId):null;const pct=Math.round((state.teacherStepIndex/Math.max(1,steps.length))*100);return `<section class="view"><div class="section-head" style="margin-top:0"><div><span class="eyebrow">Module 05 · Live Ma'am simulation</span><h2>Stand up. Ma'am is listening.</h2><p>একবারে একটি প্রশ্ন। ভুল হলে Ma'am-এর মতো ভুল ধরবে, ঠিক না হওয়া পর্যন্ত next question খুলবে না.</p></div><select class="select" id="teacher-image">${IMAGES.map((x,i)=>`<option value="${i}" ${state.image===i?"selected":""}>${x.short}</option>`).join("")}</select></div><div class="teacher-grid"><div class="panel"><div class="teacher-image-stage image-stage"><img src="${im.src}" alt="${im.name}" fetchpriority="high" decoding="async">${pin?`<button class="pin active" style="left:${pin.x}%;top:${pin.y}%">•</button>`:""}</div><div class="teacher-progress"><span style="width:${pct}%"></span></div><div class="teacher-step-meta"><span>Question ${state.teacherStepIndex+1} of ${steps.length}</span><span>${state.teacherDone} passed</span></div><div class="small" style="margin-top:10px">Look at the picture, not at a prepared paragraph. Try to speak in your own words.</div></div><div class="panel"><div class="teacher-prompt-label">Ma'am asks</div><div class="teacher-question">“${esc(step.question)}”</div><div class="teacher-hint"><b>ছোট Bangla hint:</b> ${esc(step.hint)}</div><div class="teacher-actions"><button class="btn btn-secondary btn-small" data-action="teacher-hear">🔊 Hear Ma'am</button><button class="btn btn-ghost btn-small" data-action="teacher-restart">↻ Restart this question</button></div><div class="mic-zone"><button class="mic-button ${state.listening?"listening":""}" id="mic-button" data-action="toggle-mic" aria-label="Start or stop speaking">${state.listening?"■":"🎙"}</button><h3 id="mic-title">${state.listening?"I'm listening…":"Your turn. Answer Ma'am."}</h3><p id="mic-desc">Speak a full sentence. Do not worry about small pauses.</p></div><div class="live-caption" aria-live="polite"><small>Your spoken words</small><p id="live-transcript">${esc(state.transcript||"Your answer will appear here…")} <span class="interim" id="live-interim">${esc(state.interim)}</span></p></div><textarea class="text-fallback" id="manual-text" placeholder="If the mic fails, type your own answer here.">${esc(state.transcript)}</textarea><div class="teacher-actions"><button class="btn btn-primary" id="verify-button" data-action="check-text" ${state.verifying?"disabled":""}>${state.verifying?"Ma'am is checking…":"Submit answer to Ma'am"}</button><button class="btn btn-ghost" data-action="clear-transcript">Try again</button></div><div id="verify-status" class="verify-status">${state.teacherStepVerified?"This answer passed. Continue when ready.":"Ma'am will check meaning and grammar before you can continue."}</div><div class="feedback-list" id="feedback-list">${feedbackMarkup()}</div><div class="teacher-actions"><button class="btn btn-primary" data-action="teacher-next" ${state.teacherStepVerified?"":"disabled"}>${state.teacherStepIndex===steps.length-1?"Finish rehearsal":"Next question →"}</button></div><div class="key-rule"><b>Class rule:</b> a different sentence is okay if the meaning is correct. Grammar mistakes are still corrected.</div></div></div></section>`}
function startTeacher(){state.tab="teacher";state.image=0;state.teacherStepIndex=0;state.teacherStepVerified=false;state.teacherDone=0;state.transcript="";state.interim="";state.feedback=[];state.lastVerification=null;state.practiceFull=false;render()}
function nextTeacherStep(){const steps=teacherSteps();if(!state.teacherStepVerified){notify("Ma'am has not accepted this answer yet. Fix it first.");return}if(state.teacherStepIndex>=steps.length-1){notify("Rehearsal complete. You answered every Ma'am question.");state.teacherStepIndex=0;state.teacherStepVerified=false;state.transcript="";state.feedback=[];state.lastVerification=null;render();return}state.teacherStepIndex++;state.teacherStepVerified=false;state.transcript="";state.interim="";state.feedback=[];state.lastVerification=null;render()}
function setTheme(theme){if(!["midnight","paper","ocean"].includes(theme))return;state.theme=theme;document.body.dataset.theme=theme;localStorage.setItem("speakscene-theme",theme);const sel=$("#theme-select");if(sel)sel.value=theme;notify(theme==="paper"?"Warm Paper theme applied.":theme==="ocean"?"Ocean Glass theme applied.":"Midnight theme applied.")}
function awardVerified(text,stepId="practice"){const clean=String(text||"").toLowerCase().replace(/\s+/g," ").trim();const key=`${currentImage().id}:${stepId}:${clean}`;if(!clean||state.awardedKeys.includes(key))return;state.awardedKeys.push(key);state.xp+=5;state.mastery[currentImage().id]=Math.min(100,(state.mastery[currentImage().id]||0)+5);const t=today();if(state.lastDate!==t){const y=new Date(Date.now()-86400000).toISOString().slice(0,10);state.streak=state.lastDate===y?state.streak+1:1;state.lastDate=t}saveProgress();notify("+5 XP · Ma'am verified this answer!")}
function updateLiveUI(){const transcript=state.transcript||"Your words will appear here…";const live=$("#live-transcript");if(live){live.textContent=transcript;const span=document.createElement("span");span.className="interim";span.id="live-interim";span.textContent=state.interim?" "+state.interim:"";live.appendChild(span)}const manual=$("#manual-text");if(manual&&document.activeElement!==manual)manual.value=state.transcript;const mic=$("#mic-button");if(mic){mic.classList.toggle("listening",state.listening);mic.textContent=state.listening?"■":"🎙"}const title=$("#mic-title");if(title)title.textContent=state.listening?"I'm listening…":(state.tab==="teacher"?"Your turn. Answer Ma'am.":"Tap to speak");const desc=$("#mic-desc");if(desc)desc.textContent=state.listening?"Speak naturally. You can pause and continue.":"Press the button and describe the picture in your own words.";const verify=$("#verify-button");if(verify){verify.disabled=state.verifying;verify.textContent=state.verifying?(state.tab==="teacher"?"Ma'am is checking…":"Checking…"):(state.tab==="teacher"?"Submit answer to Ma'am":"Verify my meaning + grammar")}const feedback=$("#feedback-list");if(feedback)feedback.innerHTML=feedbackMarkup();const status=$("#verify-status");if(status&&state.verifying)status.innerHTML='<span class="spinner"></span>Checking the meaning, grammar and picture details…'}
async function verifyCurrentSpeech(options={}){const textToCheck=String($("#manual-text")?.value||state.transcript||"").trim();if(!textToCheck){notify("Say or type your answer first.");return null}state.transcript=textToCheck;state.interim="";state.feedback=checkSpeech(textToCheck,!!(options.full||state.practiceFull));state.verifying=true;state.lastVerification=null;updateLiveUI();const minWait=new Promise(r=>setTimeout(r,1100));const step=state.tab==="teacher"?currentTeacherStep():null;const imageFacts=currentImage().pins.map(p=>({name:p.name,description:p.simple,cue:p.cue,kind:p.type}));try{const [response]=await Promise.all([fetch("/api/verify",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({imageId:currentImage().id,imageName:currentImage().name,mode:options.full||state.practiceFull||options.source==="projector"?"full":step?"teacher":"pin",target:step?step.expected:(state.practiceFull?"Describe the full image, including people, actions and background.":currentPin().simple),teacherQuestion:step?.question||"",transcript:textToCheck,imageFacts,localIssues:state.feedback.map(x=>({title:x.title,message:x.message}))})})]),_=await minWait;let data={};try{data=await response.json()}catch(e){}if(!response.ok){data={verdict:"unavailable",message:response.status===503?"AI verifier is not connected yet. Your answer has not been marked right and no XP was added.":(data.error||"The online checker could not complete this review."),meaning_match:0,confidence:0,meaning_ok:false,grammar_ok:false,corrections:[],natural_alternatives:[]}}state.lastVerification=data;if(data.verdict==="correct"&&data.meaning_ok===true&&data.grammar_ok===true&&(Number(data.meaning_match)||0)>=80&&(Number(data.confidence)||0)>=0.72){if(step){state.teacherStepVerified=true;state.teacherDone=Math.max(state.teacherDone,state.teacherStepIndex+1);awardVerified(textToCheck,step.id)}else{awardVerified(textToCheck,"verified-practice")}}else if(step){state.teacherStepVerified=false}return data}catch(err){await minWait;state.lastVerification={verdict:"unavailable",message:"The online checker could not be reached. No score or XP was added.",meaning_match:0,confidence:0,meaning_ok:false,grammar_ok:false,corrections:[]};return state.lastVerification}finally{state.verifying=false;updateLiveUI();if(state.projector)updateProjectorUI()}}
'''
# Insert teacher functions immediately before assignment renderer.
idx=s.index('function renderAssignment(){')
s=s[:idx]+insert+'\n'+s[idx:]
print('inserted teacher, themes, verification helpers')

# Update render routing.
rep('function render(){if(state.projector){renderProjector();return}app.innerHTML=`<div class="shell">${nav()}<main>${topbar()}${state.tab==="home"?renderHome():state.tab==="studio"?renderStudio():state.tab==="practice"?renderPractice():renderAssignment()}</main></div>${mobileNav()}`;renderToast();}',
'''function render(){if(state.projector){renderProjector();return}document.body.dataset.theme=state.theme||"midnight";app.innerHTML=`<div class="shell">${nav()}<main>${topbar()}${state.tab==="home"?renderHome():state.tab==="studio"?renderStudio():state.tab==="practice"?renderPractice():state.tab==="teacher"?renderTeacher():renderAssignment()}</main></div>${mobileNav()}`;renderToast();}''','render routing')

# Replace local checker with strict, non-positive-by-default checks.
start=s.index('function checkSpeech(text,full=false){')
end=s.index('\nfunction startListening(){',start)
new_checker=r'''function checkSpeech(text,full=false){let t=String(text||"").toLowerCase().replace(/[’‘]/g,"'");let out=[];if(!t.trim())return out;
 const singular=["laura","rosie","sarah","mo","liam","olivia","dina","jo","simon"];
 const plural=["tina and cath","jim and beth","tom and nia","they"];
 for(const n of singular){const safe=n.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');const re=new RegExp("\\b"+safe+"\\s+(?!is\\b|was\\b)(?:riding|cycling|walking|reading|sitting|standing|playing|talking|looking|carrying|holding|relaxing|painting|drawing|working|fishing|sleeping|dancing)\\b","i");if(re.test(t))out.push({kind:"warn",title:"Missing IS",message:`${n[0].toUpperCase()+n.slice(1)} is one person. Say “${n[0].toUpperCase()+n.slice(1)} is …”.`});const wrongAre=new RegExp("\\b"+safe+"\\s+are\\b","i");if(wrongAre.test(t))out.push({kind:"warn",title:"Singular subject",message:`${n[0].toUpperCase()+n.slice(1)} is one person, so use IS, not ARE.`})}
 for(const n of plural){const safe=n.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');const wrongIs=new RegExp("\\b"+safe+"\\s+is\\b","i");if(wrongIs.test(t))out.push({kind:"warn",title:"Use ARE for two or more",message:`${n[0].toUpperCase()+n.slice(1)} refers to two or more people. Say ARE, not IS.`});const missing=new RegExp("\\b"+safe+"\\s+(?!are\\b|were\\b)(?:sitting|walking|talking|playing|standing)\\b","i");if(missing.test(t))out.push({kind:"warn",title:"Missing ARE",message:`Say “${n[0].toUpperCase()+n.slice(1)} are …”. Two or more people = ARE.`})}
 const clauses=t.split(/[.!?;,]|\\bwhile\\b|\\bbut\\b|\\band\\b/).map(x=>x.trim());
 for(const clause of clauses){if(/\b(rosie|sarah|olivia|dina|laura|beth|tina|cath|nia)\b/i.test(clause)&&/\bhis\b/i.test(clause)&&!/\b(liam|jim|tom|mo|jo|simon)\b/i.test(clause))out.push({kind:"warn",title:"Check HER / HIS",message:"This clause describes a female person. Use SHE or HER, not HE or HIS."})}
 if(/\babove\s+(?:(?:a|the)\s+)?(?:carpet|mat|rug|blanket)\b/i.test(t))out.push({kind:"warn",title:"Wrong preposition",message:"Say “on a carpet”, “on a mat” or “on a blanket”, not “above”."});
 if(/\btaking\s+(?:a\s+)?coffee\b/i.test(t)||/\btake\s+coffee\b/i.test(t))out.push({kind:"warn",title:"Natural coffee phrase",message:"Say “drinking a cup of coffee” or “having a cup of coffee”."});
 if(full){const checks=[["time or weather",/morning|afternoon|evening|night|sunny|daytime|bright|weather/],["sky",/\bsky\b|blue sky/],["trees or buildings",/trees?|buildings?|background/],["pond or ducks",/pond|ducks?/],["fountain or lampposts",/fountain|lampposts?|lamp posts?/]];for(const [name,re] of checks){if(!re.test(t))out.push({kind:"neutral",title:"Background detail not mentioned",message:`Your full description has not mentioned ${name} yet. Add it if you can see it.`})}}
 return out;
}'''
s=s[:start]+new_checker+s[end:]
print('patched local grammar checker')

# Replace listening handlers to update only the transcript elements, never rebuild the app on every speech event.
start=s.index('function startListening(){')
end=s.index('\nfunction awardPractice(){',start)
new_listening=r'''function startListening(){const SR=window.SpeechRecognition||window.webkitSpeechRecognition;if(!SR){notify("Live speech recognition is not available in this browser. Use the typing box below.");return false}try{if(recognition){try{recognition.onend=null;recognition.stop()}catch(e){}}recognition=new SR();recognition.lang="en-US";recognition.continuous=true;recognition.interimResults=true;recognition.maxAlternatives=1;recognition.onstart=()=>{state.listening=true;state.lastSpeechAt=Date.now();updateLiveUI();updateProjectorUI()};recognition.onresult=e=>{let finalText="",interim="";for(let i=e.resultIndex;i<e.results.length;i++){const s=e.results[i][0].transcript;if(e.results[i].isFinal)finalText+=s+" ";else interim+=s}if(finalText){state.transcript=(state.transcript+" "+finalText).trim();state.lastSpeechAt=Date.now();if(state.projector)state.freezePin=null;sendSync({type:"speech",text:state.transcript,interim});}state.interim=interim;state.feedback=checkSpeech((state.transcript+" "+state.interim).trim(),state.projector||state.practiceFull);updateLiveUI();updateProjectorUI()};recognition.onerror=e=>{state.listening=false;const msg=e.error==="not-allowed"?"Microphone permission is blocked. Allow it in browser settings or type below.":e.error==="no-speech"?"I did not hear speech. Move closer to the phone mic and try again.":"Mic issue: "+e.error+". You can use the typing box.";notify(msg);updateLiveUI();updateProjectorUI()};recognition.onend=()=>{if(state.listening){clearTimeout(recognitionRestart);recognitionRestart=setTimeout(()=>{try{recognition.start()}catch(e){state.listening=false;updateLiveUI();updateProjectorUI()}},450)}else{updateLiveUI();updateProjectorUI()}};recognition.start();return true}catch(e){state.listening=false;notify("Could not start the microphone. Check browser permission or type your answer.");updateLiveUI();return false}}
function stopListening(){state.listening=false;clearTimeout(recognitionRestart);if(recognition){try{recognition.stop()}catch(e){}}state.interim="";state.feedback=checkSpeech(state.transcript,state.projector||state.practiceFull);updateLiveUI();updateProjectorUI()}
'''
s=s[:start]+new_listening+s[end:]
print('patched stable microphone flow')

# Replace manual verification; do not award XP for merely pressing the button.
rep('function checkManual(){const v=$("#manual-text")?.value.trim()||state.transcript.trim();if(!v){notify("Say or type one sentence first.");return}state.transcript=v;state.interim="";state.feedback=checkSpeech(v,state.projector||state.practiceFull);awardPractice();render()}',
'''function checkManual(){return verifyCurrentSpeech({full:state.projector||state.practiceFull});}''','manual verify no false XP')
rep('function clearPractice(){state.transcript="";state.interim="";state.feedback=[];render()}',
'''function clearPractice(){state.transcript="";state.interim="";state.feedback=[];state.lastVerification=null;state.teacherStepVerified=false;updateLiveUI();if(!$("#live-transcript")&&!$("#manual-text"))render();else{const status=$("#verify-status");if(status)status.textContent="Ready for a new answer."}}''','clear without blink')

# Replace score and projector functions to update only small elements while speaking.
start=s.index('function scorePresentation(){')
end=s.index('\nfunction formatTime(s)',start)
new_projector=r'''function scorePresentation(){const t=state.transcript.toLowerCase();const words=t.trim().split(/\s+/).filter(Boolean).length;const people=currentImage().pins.filter(p=>p.type!=="scene"&&p.key.some(k=>t.includes(k))).length;const peopleTotal=currentImage().pins.filter(p=>p.type!=="scene").length;const grammar=checkSpeech(t,false).filter(x=>x.kind==="warn").length;const scene=currentImage().pins.filter(p=>p.type==="scene"&&p.key.some(k=>t.includes(k))).length;const sceneTotal=currentImage().pins.filter(p=>p.type==="scene").length;let intro=(/in this picture|this picture shows|i can see/.test(t)?2:0)+(/overall|thank you|that's all|that is all/.test(t)?2:0);let peopleScore=Math.round(4*people/Math.max(1,peopleTotal));let grammarScore=state.lastVerification?.grammar_ok===true?4:Math.max(0,4-Math.min(4,grammar));let backgroundScore=Math.round(4*scene/Math.max(1,sceneTotal));let fluency=words>=80?4:words>=45?3:words>=20?2:words>=8?1:0;let total=intro+peopleScore+grammarScore+backgroundScore+fluency;return {total,intro,people:peopleScore,grammar:grammarScore,background:backgroundScore,fluency,peopleCount:people,peopleTotal,words,grammarErrors:grammar,sceneCount:scene,sceneTotal}}
function startProjector(){state.projector=true;state.projectorStart=Date.now();state.projectorSeconds=0;state.freezePin=null;state.transcript="";state.interim="";state.feedback=[];state.lastVerification=null;state.score=null;renderProjector();if(!startListening()){state.projector=false;render();return}timerInterval=setInterval(()=>{state.projectorSeconds=Math.floor((Date.now()-state.projectorStart)/1000);if(state.listening&&Date.now()-(state.lastSpeechAt||state.projectorStart)>3000){const t=state.transcript.toLowerCase();const next=currentImage().pins.find(p=>!p.key.some(k=>t.includes(k)));state.freezePin=next||null}else if(Date.now()-(state.lastSpeechAt||state.projectorStart)<=3000)state.freezePin=null;updateProjectorUI()},1000)}
async function stopProjector(){if(timerInterval)clearInterval(timerInterval);stopListening();state.projector=false;render();await verifyCurrentSpeech({full:true,source:"projector"});state.score=scorePresentation();showScore()}
function updateProjectorUI(){if(!state.projector)return;const timer=$("#projector-timer");if(timer)timer.textContent=formatTime(state.projectorSeconds);const mic=$("#projector-mic");if(mic){mic.classList.toggle("listening",state.listening);mic.textContent=state.listening?"■":"🎙"}const status=$("#projector-status");if(status)status.textContent=state.listening?"Listening · speak naturally":"Tap the mic to start";const stage=$("#projector-stage");if(stage){let existing=$("#projector-rescue");if(state.freezePin){if(!existing){existing=document.createElement("div");existing.id="projector-rescue";stage.appendChild(existing)}existing.innerHTML=`<div class="projector-pin" style="left:${state.freezePin.x}%;top:${state.freezePin.y}%"></div><div class="projector-hint">${(state.freezePin.cue.match(/[\u0980-\u09FF]+/g)||["পরেরটি"])[0]}</div>`}else if(existing)existing.remove()}}
function renderProjector(){const im=currentImage();app.innerHTML=`<div class="projector"><div class="projector-top"><span>PROJECTOR MODE · ${im.short}</span><strong id="projector-timer">${formatTime(state.projectorSeconds)}</strong><button class="btn btn-ghost btn-small" data-action="stop-projector">Finish</button></div><div class="projector-stage" id="projector-stage"><img src="${im.src}" alt="${im.name}" fetchpriority="high" decoding="async"></div><div class="projector-bottom"><button class="mic-button ${state.listening?"listening":""}" id="projector-mic" data-action="toggle-mic">${state.listening?"■":"🎙"}</button><span class="small" id="projector-status">${state.listening?"Listening · speak naturally":"Tap the mic to start"}</span></div></div>`;renderToast()}
'''
s=s[:start]+new_projector+s[end:]
print('patched no-blink projector and score')

# Update scorecard message to be explicit about practice-only estimate and AI status.
rep("Practice estimate only. This is not Ma'am's official mark. ${s.words} words detected · ${s.peopleCount}/${s.peopleTotal} people cues · ${s.grammarErrors} grammar flags.",
'''Practice estimate only. This is not Ma'am's official mark. ${s.words} words detected · ${s.peopleCount}/${s.peopleTotal} people cues · ${s.grammarErrors} local grammar flags. AI transcript check: ${state.lastVerification?.verdict==="correct"?"passed":state.lastVerification?.verdict||"not available"}. Confidence and body language cannot be judged from transcript alone.''','scorecard honesty')

# Replace handleSync speech path so the laptop never rebuilds its whole screen on each remote transcript.
rep('function handleSync(data){if(!data||!data.type)return;if(data.type==="pin"){state.image=data.image;state.pin=data.pin;render()}if(data.type==="speech"){state.transcript=data.text;state.interim=data.interim||"";state.feedback=checkSpeech(state.transcript,false);if(state.tab==="practice")render()}}',
'''function handleSync(data){if(!data||!data.type)return;if(data.type==="pin"){state.image=data.image;state.pin=data.pin;render()}if(data.type==="speech"){state.transcript=data.text||state.transcript;state.interim=data.interim||"";state.feedback=checkSpeech((state.transcript+" "+state.interim).trim(),state.practiceFull);updateLiveUI();updateProjectorUI()}}''','companion no blink')

# Replace click handler with teacher actions.
start=s.index('function handleClick(e){')
end=s.index('\nfunction closeModal()',start)
new_click=r'''function handleClick(e){const b=e.target.closest("[data-action],[data-tab],[data-pin],[data-image],[data-filter],[data-sentence],[data-assignment-image]");if(!b)return;if(b.dataset.tab){state.tab=b.dataset.tab;if(state.tab==="teacher"&&!state.transcript&&!state.lastVerification){state.teacherStepIndex=0;state.teacherStepVerified=false}render();return}if(b.dataset.image!==undefined){setImage(b.dataset.image);state.tab="studio";render();return}if(b.dataset.pin){selectPin(b.dataset.pin);return}if(b.dataset.filter){state.filter=b.dataset.filter;render();return}if(b.dataset.sentence){state.sentence=b.dataset.sentence;render();return}if(b.dataset.assignmentImage){state.assignmentImage=b.dataset.assignmentImage;render();return}const a=b.dataset.action;if(a==="start-park"){setImage(0);state.tab="studio";render()}else if(a==="quick-line"){state.tab="studio";render();speak(currentPin().simple,.85)}else if(a==="projector"){startProjector()}else if(a==="toggle-mic"){state.listening?stopListening():startListening()}else if(a==="speak-line"){speak(currentPin()[state.sentence]||currentPin().simple,b.dataset.rate||1)}else if(a==="practice-pin"){state.tab="practice";state.transcript="";state.feedback=[];state.lastVerification=null;render()}else if(a==="next-pin"){nextPin()}else if(a==="check-text"){checkManual()}else if(a==="clear-transcript"){clearPractice()}else if(a==="stop-projector"){stopProjector()}else if(a==="retry-projector"){closeModal();startProjector()}else if(a==="close-modal"){closeModal()}else if(a==="companion"){openCompanion()}else if(a==="create-room"){createRoom()}else if(a==="join-room"){joinRoom($("#join-code")?.value.trim()||"")}else if(a==="reset-checks"){state.checks={};saveProgress();render()}else if(a==="teacher-hear"){speak(currentTeacherStep().question,.88)}else if(a==="teacher-restart"){state.transcript="";state.interim="";state.feedback=[];state.lastVerification=null;state.teacherStepVerified=false;render()}else if(a==="teacher-next"){nextTeacherStep()}}
'''
s=s[:start]+new_click+s[end:]
print('patched click actions')

# Update change/input/keyboard listeners and init.
rep('document.addEventListener("change",e=>{if(e.target.id==="image-select"||e.target.id==="practice-image")setImage(e.target.value);if(e.target.id==="practice-pin"){state.practiceFull=e.target.value==="all";if(!state.practiceFull)state.pin=e.target.value;state.feedback=[];render()}if(e.target.dataset.check){state.checks[e.target.dataset.check]=e.target.checked;saveProgress()}});',
'''document.addEventListener("change",e=>{if(e.target.id==="image-select"||e.target.id==="practice-image")setImage(e.target.value);if(e.target.id==="teacher-image"){state.image=Number(e.target.value);state.teacherStepIndex=0;state.teacherStepVerified=false;state.transcript="";state.feedback=[];state.lastVerification=null;render()}if(e.target.id==="theme-select")setTheme(e.target.value);if(e.target.id==="practice-pin"){state.practiceFull=e.target.value==="all";if(!state.practiceFull)state.pin=e.target.value;state.feedback=[];state.lastVerification=null;render()}if(e.target.dataset.check){state.checks[e.target.dataset.check]=e.target.checked;saveProgress()}});''','change listeners')
rep('document.addEventListener("input",e=>{if(e.target.id==="manual-text"){state.transcript=e.target.value;state.feedback=checkSpeech(state.transcript,false)}})',
'''document.addEventListener("input",e=>{if(e.target.id==="manual-text"){state.transcript=e.target.value;state.interim="";state.feedback=checkSpeech(state.transcript,state.practiceFull);state.lastVerification=null;updateLiveUI()}})''','input listeners')
rep('document.addEventListener("keydown",e=>{if(e.code==="Space"&&!["INPUT","TEXTAREA","SELECT"].includes(document.activeElement.tagName)&&!state.projector){e.preventDefault();if(state.tab==="practice"){state.listening?stopListening():startListening()}}});',
'''document.addEventListener("keydown",e=>{if(e.code==="Space"&&!["INPUT","TEXTAREA","SELECT","BUTTON"].includes(document.activeElement.tagName)&&!state.projector){if(state.tab==="practice"||state.tab==="teacher"){e.preventDefault();state.listening?stopListening():startListening()}}});''','keyboard mic shortcut')
rep('function init(){loadProgress();render();renderAutoJoin()}',
'''function init(){loadProgress();document.body.dataset.theme=state.theme;render();renderAutoJoin()}''','init theme restore')

# Make the four image cards more explicit about source resolution.
s=s.replace('loading="lazy"','loading="lazy" decoding="async"')

# Write v2 index.
out=Path('/mnt/data/speakscene_v2/index.html')
out.write_text(s)
print('wrote',out,'bytes',out.stat().st_size)
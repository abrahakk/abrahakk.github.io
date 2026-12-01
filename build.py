
from html import escape
from pathlib import Path

NAME = "Abraha Kuflu Kiflegergis"
TITLE = "Machine Learning Engineer | Deep Reinforcement Learning | Robotics | Advanced AI"          # short line under your name

ABOUT = """I am a Machine Learning Engineer interested in developing intelligent systems through machine learning, deep learning, and reinforcement learning.

My technical interests focus on autonomous systems, multi-agent learning, robotics, and advanced AI architectures. I enjoy understanding the mathematical foundations of algorithms and translating theoretical concepts into practical engineering solutions."""

# FEATURED PROJECT: the box at the top, next to your name
SHOW_ROBOT_DEMO = False   # True shows the moving robot demo
FEATURED_IMAGE = ""       # or a picture/GIF file name, e.g. "my-project.gif"
FEATURED_CAPTION = ""     # the explanation under the box

PROJECTS = [        
    {"name": "", "description": "", "link": ""},
    {"name": "", "description": "", "link": ""},
    {"name": "", "description": "", "link": ""},
]

SKILLS = " Programming: Python

Machine Learning: PyTorch, Scikit-learn, Pandas, NumPy

Deep Learning: Neural Networks, Deep Q-Networks, PPO, A2C

Reinforcement Learning: Value-Based Learning, Policy Optimization, Multi-Agent RL

Engineering: FastAPI, Docker, Redis, Git, Linux

Data Engineering: Apache Spark, Kafka "         # separate with commas
EDUCATION = ""

EMAIL = ""
GITHUB = ""         # full address, starting with https://
LINKEDIN = ""       # full address, starting with https://
# ================= END OF CONTENT ======================


def text(value, placeholder):
    if value.strip():
        return escape(value.strip()).replace("\n", "<br>")
    return f'<span class="empty">{placeholder}</span>'


def link(url, label):
    if url.strip().startswith(("https://", "http://")):
        return f'<a href="{escape(url.strip())}">{label}</a>'
    return f'<span class="empty">{label}</span>'


ROBOT_JS = r"""
const N=24,cv=document.getElementById('map'),g=cv.getContext('2d'),S=cv.width/N;
let wall,seen,bots,done,running=!matchMedia('(prefers-reduced-motion: reduce)').matches,wait=0;
const nb=i=>{const x=i%N,y=i/N|0,r=[];if(x)r.push(i-1);if(x<N-1)r.push(i+1);if(y)r.push(i-N);if(y<N-1)r.push(i+N);return r};
function look(p){for(let dy=-2;dy<=2;dy++)for(let dx=-2;dx<=2;dx++){const x=p%N+dx,y=(p/N|0)+dy;if(x>=0&&y>=0&&x<N&&y<N&&Math.abs(dx)+Math.abs(dy)<=3)seen[y*N+x]=1}}
function init(){wall=Array.from({length:N*N},()=>Math.random()<.17?1:0);seen=Array(N*N).fill(0);bots=[0,N-1,N*(N-1)];bots.forEach(p=>{wall[p]=0;look(p)});done=false}
function next(start,claimed){const prev=new Map([[start,-1]]),q=[start];for(let k=0;k<q.length;k++){const c=q[k];if(c!==start&&!claimed.has(c)&&nb(c).some(n=>!seen[n])){let s=c;while(prev.get(s)!==start)s=prev.get(s);claimed.add(c);return s}for(const n of nb(c))if(!prev.has(n)&&seen[n]&&!wall[n]){prev.set(n,c);q.push(n)}}return null}
function step(){const claimed=new Set();let moved=false;bots=bots.map(p=>{let n=next(p,claimed);if(n===null)n=next(p,new Set());if(n===null)return p;moved=true;look(n);return n});done=!moved}
function draw(){const s=getComputedStyle(document.documentElement),v=n=>s.getPropertyValue(n).trim();g.fillStyle=v('--line');g.fillRect(0,0,cv.width,cv.width);
for(let i=0;i<N*N;i++){if(!seen[i])continue;g.fillStyle=wall[i]?v('--ink'):v('--panel');g.fillRect(i%N*S+1,(i/N|0)*S+1,S-2,S-2)}
bots.forEach((p,k)=>{g.fillStyle=v(k===1?'--signal':'--accent');g.beginPath();g.arc(p%N*S+S/2,(p/N|0)*S+S/2,S*.42,0,7);g.fill()});
document.getElementById('cov').textContent='Mapped '+Math.round(seen.filter(Boolean).length/(N*N)*100)+'%'}
const t=document.getElementById('toggle');const label=()=>t.textContent=running?'Pause':'Play';
t.onclick=()=>{running=!running;label()};
document.getElementById('reset').onclick=()=>{init();draw()};
init();for(let i=0;i<8;i++)step();label();draw();
setInterval(()=>{if(running){if(done){if(++wait>15){init();wait=0}}else step()}draw()},220);
"""

script = ""
if SHOW_ROBOT_DEMO:
    media = ('<canvas id="map" width="600" height="600" role="img" aria-label="Robots exploring a grid map"></canvas>'
             '<p><button id="toggle" type="button">Pause</button> <button id="reset" type="button">New map</button> <span id="cov"></span></p>')
    script = f"<script>{ROBOT_JS}</script>"
elif FEATURED_IMAGE.strip():
    media = f'<img src="{escape(FEATURED_IMAGE.strip())}" alt="Featured project">'
else:
    media = f'<p>{text("", "Your demo or picture")}</p>'
featured = f'<figure>{media}<figcaption>{text(FEATURED_CAPTION, "Explain your project")}</figcaption></figure>'

projects = "".join(
    f'<article><h3>{text(p["name"], "Project name")}</h3>'
    f'<p>{text(p["description"], "Project description")}</p>'
    f'{link(p["link"], "Project link")}</article>'
    for p in PROJECTS
)
skills = "".join(f"<li>{escape(s.strip())}</li>" for s in SKILLS.split(",") if s.strip())
skills = f"<ul>{skills}</ul>" if skills else f"<p>{text('', 'Your skills')}</p>"

STYLE = """
:root{--bg:#eef1f5;--panel:#fff;--ink:#0f1a2e;--mute:#5a6579;--line:#cfd6e2;--accent:#1d52d6}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0b1220;--panel:#121c2f;--ink:#e8edf6;--mute:#9fadc4;--line:#263450;--accent:#7da2ff;color-scheme:dark}}
:root[data-theme=dark]{--bg:#0b1220;--panel:#121c2f;--ink:#e8edf6;--mute:#9fadc4;--line:#263450;--accent:#7da2ff;color-scheme:dark}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,sans-serif;overflow-wrap:anywhere}
.wrap{max-width:900px;margin:auto;padding-block:24px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
nav{display:flex;flex-wrap:wrap;gap:20px}a{color:var(--accent)}
header{padding-block:40px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:32px;align-items:center}
header>*{min-width:0}figure{margin:0;background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:14px}
figure img{max-width:100%;display:block}canvas{width:100%;aspect-ratio:1;display:block}figcaption{font-size:14px;color:var(--mute);margin-top:10px}h1{font-size:clamp(2.2rem,7vw,3.8rem);line-height:1.1;margin:0}
section{border-top:1px solid var(--line);padding-block:28px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:16px}
article{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:18px}
ul{display:flex;flex-wrap:wrap;gap:8px;padding:0;list-style:none}li{border:1px solid var(--line);background:var(--panel);padding:6px 14px;border-radius:4px}
.empty{color:var(--mute);font-style:italic;font-weight:400}
"""

body = f"""<div class="wrap">
<nav><a href="#about">About</a><a href="#projects">Projects</a><a href="#skills">Skills</a><a href="#education">Education</a><a href="#contact">Contact</a></nav>
<header><div><h1>{text(NAME, "Your name")}</h1><p>{text(TITLE, "Your title")}</p></div>{featured}</header>
<section id="about"><h2>About me</h2><p>{text(ABOUT, "Write about yourself")}</p></section>
<section id="projects"><h2>Projects</h2><div class="grid">{projects}</div></section>
<section id="skills"><h2>Skills</h2>{skills}</section>
<section id="education"><h2>Education</h2><p>{text(EDUCATION, "Your education")}</p></section>
<section id="contact"><h2>Contact</h2><p>{text(EMAIL, "Your email")}</p><p>{link(GITHUB, "GitHub")} &nbsp; {link(LINKEDIN, "LinkedIn")}</p></section>
</div>"""

page_title = escape(NAME.strip() or "My Portfolio")
folder = Path(__file__).parent
(folder / "index.html").write_text(
    '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
    f"<title>{page_title}</title>\n<style>{STYLE}</style>\n</head>\n<body>\n{body}\n{script}\n</body>\n</html>\n",
    encoding="utf-8")
print("Done: index.html created")

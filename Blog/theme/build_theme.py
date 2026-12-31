#!/usr/bin/env python3
"""Builds flowpilot-blogger-theme.xml (upload in Blogger > Theme > Restore) and local mocks from the same CSS and markup.
Usage: build_theme.py MOCK_DIR"""
import base64,re,sys,html,os
from xml.dom import minidom
R="/mnt/project-files/"; T=R+"blog/theme/"; M=sys.argv[1]
css=open(T+"theme.css").read(); js=open(T+"theme.js").read()
def ic(n): return "data:image/svg+xml;base64,"+base64.b64encode(open(R+f"concept-shorts/icons/{n}.svg","rb").read()).decode()
mark="<svg class='mark' viewBox='0 0 100 100' aria-hidden='true'><defs><linearGradient id='fpg' x1='0' x2='1' y1='1' y2='0'><stop offset='0' stop-color='#c84fe8'/><stop offset='1' stop-color='#35d6ff'/></linearGradient></defs><circle cx='50' cy='50' r='46' fill='none' stroke='url(#fpg)' stroke-width='4'/><path d='M22 48 82 24 60 62 48 54Z' fill='url(#fpg)'/><path d='M48 54 60 62 52 78Z' fill='#6a4df0'/></svg>"
xl="<svg class='ti' viewBox='0 0 48 48' aria-hidden='true'><rect x='4' y='4' width='40' height='40' rx='7' fill='#107c41'/><path d='M4 15h40M4 25h40M4 34h40M15 15v29M25 15v29M34 15v29' stroke='#fff' stroke-width='1.8' opacity='.85'/></svg>"
topics=[("Power Apps","Build simple apps for everyday work","PowerApps"),("Power Automate","Let repeated tasks run by themselves","PowerAutomate"),("Excel","Formulas and features explained clearly",None),("Power BI","Turn numbers into clear reports","PowerBI"),("Copilot Studio","Create AI agents that answer questions","CopilotStudio")]
nav=[("Power Apps","/search/label/Power%20Apps"),("Power Automate","/search/label/Power%20Automate"),("Excel","/search/label/Excel"),("Start here","/p/start-here.html"),("About","/p/about.html")]
links=lambda L:"".join(f"<a href='{u}'>{n}</a>" for n,u in L)
YT="https://www.youtube.com/@powerflowpilot"
header=f"""<a class='skip' href='#main'>Skip to content</a>
<header class='top'><div class='wrap'><a class='brand' href='/'>{mark}<span>Flow<b>Pilot</b></span></a><nav aria-label='Main'>{links(nav)}</nav><form action='/search' class='find' role='search'><input aria-label='Search the guides' name='q' placeholder='Search guides' type='search'/><button type='submit'>Search</button></form></div></header>"""
tiles="".join(f"<a href='/search/label/{n.replace(' ','%20')}'>"+(f"<img alt='' class='ti' src='{ic(i)}'/>" if i else xl)+f"<span><strong>{n}</strong>{d}</span></a>" for n,d,i in topics)
hero=f"""<section class='hero'><div class='wrap'><div><h1>Power Platform and Excel, made simple</h1><p>Free step-by-step guides for beginners. Follow along with clear screenshots, copy the formulas, and build something useful today.</p><p class='acts'><a class='btn' href='/p/start-here.html'>Start here</a><a class='btn line' href='{YT}'>Watch on YouTube</a></p></div><div class='tiles'>{tiles}</div></div></section>"""
vids=[("yGCYtseB264","Making decisions with If and Switch"),("jWUy6P2DMNY","Create a SharePoint list"),("7rGh0SBw3YE","Show SharePoint data in a gallery")]
course="<section class='course'><div class='wrap'><h2>Prefer to watch? Follow the free course</h2><p>Power Apps for beginners, one small idea per video. No coding needed.</p><div class='grid'>"+"".join(f"<a class='vid' href='https://youtu.be/{i}'><img alt='' loading='lazy' src='https://i.ytimg.com/vi/{i}/mqdefault.jpg'/><strong>{t}</strong></a>" for i,t in vids)+"</div><p><a class='btn' href='/p/start-here.html'>See the whole course</a></p></div></section>"
footer=f"""<footer class='foot'><div class='wrap'><div><a class='brand' href='/'>{mark}<span>Flow<b>Pilot</b></span></a><p>Power Platform and Excel tutorials for beginners.</p></div><nav aria-label='Topics'><strong>Topics</strong>{links([(n,'/search/label/'+n.replace(' ','%20')) for n,_,_ in topics])}</nav><nav aria-label='Site'><strong>FlowPilot</strong>{links([('Start here','/p/start-here.html'),('About','/p/about.html'),('Contact','/p/contact.html'),('YouTube channel',YT)])}</nav><nav aria-label='Policies'><strong>Policies</strong>{links([('Privacy policy','/p/privacy-policy.html'),('Disclaimer','/p/disclaimer.html')])}</nav></div><p class='wrap small'>The guides on this site share our own views and understanding, for general learning. Please check the official <a href='https://learn.microsoft.com/'>Microsoft Learn</a> and <a href='https://support.microsoft.com/'>Microsoft Support</a> documentation before you rely on them. FlowPilot is an independent site and is not affiliated with Microsoft. Microsoft, Power Apps, Power Automate, Power BI, Copilot Studio and Excel are trademarks of the Microsoft group of companies.</p></footer>"""
fonts="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono&amp;family=IBM+Plex+Sans:ital,wght@0,400;0,600;0,700;1,400&amp;display=swap"
fav=("data:image/svg+xml;base64,"+base64.b64encode(mark.replace("<svg class='mark'","<svg xmlns='http://www.w3.org/2000/svg'").encode()).decode())
card="""<article class='card'><a expr:href='data:post.url'><b:if cond='data:post.featuredImage'><img alt='' expr:src='resizeImage(data:post.featuredImage, 640, "16:9")' height='360' loading='lazy' width='640'/><b:else/><span class='noimg'/></b:if></a><div><b:if cond='data:post.labels'><span class='tag'><data:post.labels.first.name/></span></b:if><h3><a expr:href='data:post.url'><data:post.title/></a></h3><p><b:eval expr='snippet(data:post.snippets.long, {length: 130, links: false})'/></p></div></article>"""
def form(p): return ""
theme=f"""<?xml version="1.0" encoding="UTF-8" ?>
<!DOCTYPE html>
<html b:css='false' b:defaultwidgetversion='2' b:layoutsVersion='3' b:responsive='true' expr:dir='data:blog.languageDirection' expr:lang='data:blog.locale' xmlns='http://www.w3.org/1999/xhtml' xmlns:b='http://www.google.com/2005/gml/b' xmlns:data='http://www.google.com/2005/gml/data' xmlns:expr='http://www.google.com/2005/gml/expr'>
<head>
<meta content='width=device-width, initial-scale=1' name='viewport'/>
<title><b:if cond='data:view.isHomepage'>FlowPilot: Power Platform and Excel tutorials for beginners<b:else/><data:view.title.escaped/></b:if></title>
<b:include data='blog' name='all-head-content'/>
<link href='{fav}' rel='icon' type='image/svg+xml'/>
<link href='https://fonts.gstatic.com' rel='preconnect'/>
<link href='{fonts}' rel='stylesheet'/>
<b:skin><![CDATA[
{css}
]]></b:skin>
</head>
<body>
{header}
<b:if cond='data:view.isHomepage'>{hero}</b:if>
<main id='main'>
<b:section class='main' id='main-section' name='Main'>
<b:widget id='Blog1' locked='true' title='Blog Posts' type='Blog' version='2' visible='true'>
<b:includable id='main' var='top'>
<b:if cond='data:view.isSingleItem'>
<b:loop values='data:posts' var='post'>
<article class='post'>
<div class='phead'><div class='wrap'><b:if cond='data:view.isPost'><b:if cond='data:post.labels'><a class='tag' expr:href='data:post.labels.first.url'><data:post.labels.first.name/></a></b:if></b:if><h1><data:post.title/></h1><b:if cond='data:view.isPost'><p class='meta'><time expr:datetime='data:post.date.iso8601'><data:post.date/></time><span class='mins'/></p></b:if></div></div>
<div class='wrap cols'><aside class='toc'/><div class='body fp-post' expr:id='&quot;post-body-&quot; + data:post.id'><data:post.body/><b:if cond='data:view.isPost'><aside class='fp-disc'><strong>Please note:</strong> this guide shares our own views and understanding. Microsoft updates its products often, so please check the steps with the official <a href='https://learn.microsoft.com/'>Microsoft Learn</a> or <a href='https://support.microsoft.com/'>Microsoft Support</a> documentation. <a href='/p/disclaimer.html'>Read our full disclaimer</a>.</aside></b:if></div></div>
<b:if cond='data:view.isPost'><section class='more' hidden='hidden'><div class='wrap'><h2>More guides</h2><div class='grid'/></div></section></b:if>
</article>
</b:loop>
<b:else/>
<section class='list'><div class='wrap'>
<b:if cond='data:view.isHomepage'><h2>Latest guides</h2><b:elseif cond='data:view.search.label'/><h1><data:view.search.label/> guides</h1><b:elseif cond='data:view.search.query'/><h1>Search results for &#8220;<data:view.search.query/>&#8221;</h1><b:else/><h1>All guides</h1></b:if>
<b:if cond='data:posts.empty'><b:if cond='data:view.isHomepage'><p class='none'>Our first guides are on the way. Until then, you can <a href='{YT}'>watch our videos</a>.</p><b:else/><p class='none'>We don&#39;t have a guide here yet. New ones are on the way. <a href='/'>See the latest guides</a> or <a href='{YT}'>watch our videos</a>.</p></b:if><b:else/>
<div class='grid'><b:loop values='data:posts' var='post'>{card}</b:loop></div></b:if>
<p class='pager'><b:if cond='data:newerPageUrl'><a class='btn' expr:href='data:newerPageUrl'>Newer guides</a></b:if><b:if cond='data:olderPageUrl'><a class='btn' expr:href='data:olderPageUrl'>Older guides</a></b:if></p>
</div></section>
</b:if>
</b:includable>
</b:widget>
</b:section>
<b:if cond='data:view.isError'><section class='list'><div class='wrap'><h1>We couldn&#39;t find that page</h1><p class='none'>The link may be old or mistyped. <a href='/'>See the latest guides</a>.</p></div></section></b:if>
</main>
<b:if cond='data:view.isHomepage'>{course}</b:if>
{footer}
<script>//<![CDATA[
{js}
//]]></script>
</body>
</html>
"""
minidom.parseString(theme.encode()); open(T+"flowpilot-blogger-theme.xml","w").write(theme)
# mocks
def pg(name,title,inner): open(f"{M}/{name}.html","w").write(f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{title}</title><link href='{fonts}' rel='stylesheet'><style>{css}</style></head><body>{header}{inner}{footer}<script>{js}</script></body></html>")
P=R+"blog/posts/power-apps-variables/"; body=open(P+"post-for-blogger.html").read().replace('src="images/',f'src="{M}/images/')
os.system(f"mkdir -p {M}/images; cp {P}images/* {M}/images/")
mc=lambda t,l,p,im:f"<article class='card'><a href='#'>"+(f"<img alt='' src='{im}'>" if im else "<span class='noimg'></span>")+f"</a><div><span class='tag'>{l}</span><h3><a href='#'>{t}</a></h3><p>{p}</p></div></article>"
VT="Power Apps variables explained: Set vs UpdateContext"
pg("home","FlowPilot",hero+"<main id='main'><section class='list'><div class='wrap'><h2>Latest guides</h2><div class='grid'>"+mc(VT,"Power Apps","Someone types their name on the first screen of our app. We move to the next screen, and we'd like it to say hello...",f"{M}/images/00-power-apps-variables-cover.png")+"</div></div></section></main>"+course)
pg("post",VT,f"<main id='main'><article class='post'><div class='phead'><div class='wrap'><a class='tag' href='#'>Power Apps</a><h1>{VT}</h1><p class='meta'><time>December 31, 2026</time><span class='mins'></span></p></div></div><div class='wrap cols'><aside class='toc'></aside><div class='body fp-post'>{body}</div></div></article></main>")
for f in os.listdir(R+"blog/pages"):
    if f.endswith(".html"):
        t=f[:-5].replace("-"," ").capitalize(); pg("page-"+f[:-5],t,f"<main id='main'><article class='post'><div class='phead'><div class='wrap'><h1>{t}</h1></div></div><div class='wrap cols'><aside class='toc'></aside><div class='body fp-post'>{open(R+'blog/pages/'+f).read()}</div></div></article></main>")
print(len(theme))

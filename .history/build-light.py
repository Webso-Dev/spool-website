# Builds the three subpages in the light design. Run from the site folder: python3 .history/build-light.py
# The header, footer and closing card are taken from index.html, so edit them there.
import re
s=open('index.html').read()
SITE='https://www.hellospool.com'
def between(a,b,inc=True):
    i=s.index(a); j=s.index(b,i)+(len(b) if inc else 0); return s[i:j]
HEADER=between('<header class="top">','</header>')
FOOTER=between('    <footer class="in">','</footer>')
CLOSING=between('    <section class="in" id="call">','</section>')
HEADTAIL=between('<link rel="icon" href="assets/spool-favicon.svg','</head>')
HEADTAIL=re.sub(r'<script type="application/ld\+json">.*?</script>\n','',HEADTAIL,flags=re.S)
SCRIPT=re.search(r'<script src="assets/home\.js[^>]*></script>',s).group(0)
STACK=re.search(r'<div class="stack">.*?\n      </div>',s,re.S).group(0)

M={'up':["...#...","..###..",".#####.","...#...","...#...","...#...","...#..."],
'stack':[".......","#######",".......","#######",".......","#######","......."],
'plug':[".#...#.",".#...#.","#######","#######",".#####.","..###..","...#..."],
'shield':["#######","#######","#######",".#####.",".#####.","..###..","...#..."],
'check':[".......","......#",".....#.","#...#..",".#.#...","..#....","......."],
'plus':["...#...","...#...","...#...","#######","...#...","...#...","...#..."],
'eye':[".......","..###..",".#...#.","#..#..#",".#...#.","..###..","......."],
'mail':["#######","##...##","#.#.#.#","#..#..#","#.....#","#######","......."],
'grid':["###.###","###.###","###.###",".......","###.###","###.###","###.###"],
'bars':["#......","#......","#..#...","#..#...","#..#..#","#..#..#","#..#..#"],
'cloud':[".......","..##...",".####..","######.","#######","#######","......."],
'lock':["..###..",".#...#.",".#...#.","#######","###.###","###.###","#######"],
'arrow':[".......","....#..",".....#.","#######",".....#.","....#..","......."],
'person':["..###..","..###..","..###..",".......",".#####.","#######","#######"]}
def dots(k,cls='dots'): return '<svg class="'+cls+'" viewBox="0 0 70 70" aria-hidden="true">'+''.join('<circle cx="%d" cy="%d" r="3.4"%s/>'%(x*10+5,y*10+5,' class="on"' if ch=='#' else '') for y,r in enumerate(M[k]) for x,ch in enumerate(r))+'</svg>'
def cells(items,after=''):
    # items: (icon key or raw html or '', heading, text)
    li=''.join('\n        <li>'+(dots(i) if i in M else i)+f'<h3>{h}</h3><p>{t}</p></li>' for i,h,t in items)
    return f'<div class="scope">\n      <ul class="work">{li}\n      </ul>{after}\n    </div>'
def sec(h,p,body,id_=''):
    return f'''
  <section class="sec in"{' id="'+id_+'"' if id_ else ''}>
    <div class="head"><h2>{h}</h2>
    <p>{p}</p></div>
    {body}
  </section>
'''
def slab(h,p,steps):
    li=''.join(f'\n        <li><b>{n+1}</b><h3>{a}</h3><p>{b}</p></li>' for n,(a,b) in enumerate(steps))
    return f'''
  <section class="sec in">
    <div class="slab">
      <div class="head"><h2>{h}</h2>
      <p>{p}</p></div>
      <ol class="three row">{li}
      </ol>
    </div>
  </section>
'''
def closing(h=None,p=None):
    c=CLOSING
    if h: c=re.sub(r'<h2>.*?</h2>',f'<h2>{h}</h2>',c)
    if p: c=re.sub(r'(</h2>\s*)<p>.*?</p>',lambda m:m.group(1)+f'<p>{p}</p>',c,count=1,flags=re.S)
    return c
PAGES=[]
def page(file,title,desc,h1,lead,body,close=None):
    slug=file[:-5]; PAGES.append(slug); url=f'{SITE}/{slug}'; t=f'{title} | Spool'
    for x in (title,desc,h1,lead,body,close or ''):
        txt=re.sub(r'<svg.*?</svg>|<[^>]+>','',x,flags=re.S)
        bad=re.findall(r'.{0,20}(?:[:;—–]|--).{0,20}',txt)
        assert not bad,(file,bad)   # house rule: no colons, semicolons or dashes in the copy
    head=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#FFFFFF">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="Spool">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_GB">
<meta property="og:image" content="{SITE}/assets/og-home.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/assets/og-home.png">
'''
    header=HEADER.replace(f'<a href="{slug}">',f'<a href="{slug}" aria-current="page">',1)
    html=head+HEADTAIL+f'''
<body>

{header}

<main>
  <div class="sky">
    <section class="phero in">
      <canvas class="ofield" aria-hidden="true"></canvas>
      <p class="crumb glass">{title}</p>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
    </section>
{body}
  </div>

  <div class="night">
{close if close is not None else closing()}

{FOOTER}
  </div>
</main>
{SCRIPT}
</body>
</html>
'''
    open(file,'w').write(html); print('wrote',file,len(html))

# ---- What we maintain
WORK=between('<ul class="work">','</ul>'); SYSTEMS=between('<p class="systems">','</p>')
page('what-we-maintain.html','What we maintain','The kinds of maintenance Spool takes over for custom business software. Version updates, infrastructure, APIs, security fixes, bug fixes and small improvements.',
 'The custom systems your business runs on','Someone built them for you, an outside vendor or your own team, and someone still has to keep them running. Think order handling, production planning and the integrations around your ERP.',
 sec('Six kinds of work','Everything a system needs to keep running and stay up to date. We don’t rebuild it.',f'<div class="scope">\n      {WORK}\n      {SYSTEMS}\n    </div>')
 +'\n  <section class="in">\n      '+STACK+'\n  </section>\n')

# ---- How it works
page('how-it-works.html','How it works','What happens when Spool takes over the maintenance of your custom software. How work is found, done within the limits you set, and written down.',
 'From a problem to production, without a meeting','Spool finds the maintenance work, does it, and writes down what it did. Here is what that looks like from your side.',
 slab('Six steps, the same for every change','Spool’s AI does these on its own. A person steps in only where you have said one should.',[
  ('It finds the work','Spool watches for new versions, API changes, security vulnerabilities and errors in production. Your team can send requests too.'),
  ('It plans the change','Each ticket gets a plan before any code is written. Security vulnerabilities go to the front of the queue.'),
  ('It builds and tests','The change is made in your repository and run against your tests.'),
  ('It checks against your limits','You decide what can go live on its own. Anything else waits for a Spool engineer or for your approval.'),
  ('It goes live','The change is deployed to production through your own pipeline and cloud accounts.'),
  ('It is written down','A changelog entry, a decision record and an audit trail are added to your repository.')])
 +sec('Getting started','Two to three weeks from the first call to the first finished tickets.',cells([
  ('eye','We look at your systems','Free of charge. You get a fixed estimate before anything starts.'),
  ('plug','We set up in your tools','In your own Jira, GitHub, Sentry and cloud accounts. You don’t need to build anything first.'),
  ('lock','You set the limits','You decide what goes live on its own and what waits for you.')]))
 +sec('Working with Spool','You won’t need much on your side.',cells([
  ('person','One person on your side','An architect or a product owner is enough.'),
  ('stack','One queue, one owner','You never chase two organisations for one change.'),
  ('check','Every ticket finished','Each ticket we accept gets done.')])))

# ---- Pricing: kept short on purpose. No figures, the page leads to the call.
page('pricing.html','Pricing','Spool is priced on finished maintenance work, with a fixed price agreed after we look at your systems. No hourly billing.',
 'You pay for finished work, not for hours','You get one fixed price for maintaining your systems, and we agree it before we start. Tell us what you run and we’ll give you an estimate.',
 sec('How pricing works','Every setup is different, so the price is set for yours.',cells([
  ('check','You pay for finished work','Not for hours, and not for developer-months.'),
  ('eye','We look at your systems first','Free of charge, before you commit to anything.'),
  ('lock','One fixed price','Agreed before we start, so you know the cost in advance.')]))
 +'''
  <section class="sec in" id="partners">
    <div class="partner">
      <div>
        <p class="crumb glass">Design partners</p>
        <h2>We are looking for design partners</h2>
        <p>We’re taking on our first customers as design partners. If your business depends on custom software, we’d like to talk.</p>
        <a class="btn" href="#call">Become a design partner</a>
      </div>
      <ul>
        <li>You work closely with us</li>
        <li>Your systems are among the first we take on</li>
        <li>Your feedback shapes what we build next</li>
      </ul>
    </div>
  </section>
''',
 close=closing('Become a design partner','Three quick questions, then a 30-minute call. Bring your vendor contract and a rough idea of the backlog.'))

open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>'+SITE+'/</loc></url>\n'+''.join(f'  <url><loc>{SITE}/{x}</loc></url>\n' for x in sorted(PAGES))+'</urlset>\n')

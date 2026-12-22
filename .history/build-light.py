# Builds the two subpages in the light design. Run from the site folder: python3 .history/build-light.py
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
PAGES=[]
def page(file,title,desc,h1,lead,body):
    slug=file[:-5]; PAGES.append(slug); url=f'{SITE}/{slug}'; t=f'{title} | Spool'
    for x in (title,desc,h1,lead,body):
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
{CLOSING}

{FOOTER}
  </div>
</main>
{SCRIPT}
</body>
</html>
'''
    open(file,'w').write(html); print('wrote',file,len(html))

# ---- What we do
WORK=between('<ul class="work">','</ul>'); SYSTEMS=between('<p class="systems">','</p>')
page('what-we-do.html','What we do','Spool automates software development. New features, new applications, integrations, testing, bug fixes and improvements.',
 'The work of building software, taken care of','There is always more to build than there is time for. Spool automates the development work, so your ideas turn into working software sooner.',
 sec('Six kinds of work','From something completely new to a small fix in what you already have.',f'<div class="scope">\n      {WORK}\n      {SYSTEMS}\n    </div>'))

# ---- How it works
page('how-it-works.html','How it works','How software gets built with Spool. You say what you need, Spool does the development work, and you decide what goes live.',
 'You bring the idea, Spool does the building','You say what you need and make the decisions. Spool takes care of the development work in between.',
 slab('Six steps from idea to release','The same simple path for a small fix and a new application.',[
  ('Describe','You tell us what you need, in your own words.'),
  ('Plan','The idea is turned into a clear plan before any code is written.'),
  ('Build','The software is written, with as much of the work automated as possible.'),
  ('Test','The result is checked to make sure it does what it should.'),
  ('Review','You look at the result and ask for changes if something is not right.'),
  ('Release','When you are happy with it, it goes live.')])
 +sec('Getting started','It begins with a conversation.',cells([
  ('mail','Tell us what you need','A rough idea is enough. You don’t need a finished specification.'),
  ('eye','We look at it together','We talk through what you want to build and what you already have.'),
  ('arrow','We agree where to begin','Usually with something small, so you can see how it works.')]))
 +sec('Working with Spool','Less time spent on development work, more on deciding what to build.',cells([
  ('person','You stay in charge','You set the direction and the priorities.'),
  ('stack','One step at a time','Work moves forward in small pieces that are easy to review.'),
  ('check','No surprises','You know what is being worked on and what comes next.')])))

open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>'+SITE+'/</loc></url>\n'+''.join(f'  <url><loc>{SITE}/{x}</loc></url>\n' for x in sorted(PAGES))+'</urlset>\n')

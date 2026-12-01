from pathlib import Path
from html import escape
import json
import hashlib

ROOT = Path(__file__).resolve().parent
D = ROOT

def t(zh, en, tag='span', cls=''):
    return f'<{tag} class="{cls}">{escape(en)}</{tag}>'

projects = [
dict(id='shadow-anchor', name='Shadow Anchor', kind='digital', year='2026', engine='Unity',
     type=['回合制策略','Turn-based strategy'], role=['游戏设计 / 开发','Game design / Development'],
     short=['把未来的位置，变成当下的策略。','Make a future position part of the present decision.'],
     intro=['观察巡逻，布置标记，在三个敌人回合后传送。围绕延迟传送设计的潜行解谜游戏，包含十二个手工关卡。','Study patrols, place a marker, and teleport after three enemy turns. A stealth puzzle game built around delayed teleportation, across twelve handcrafted levels.'],
     cover='shadow-14.webp', images=[('shadow-14.webp','将巡逻、平台与机关组合的关卡。','A level combining patrols, platforms, and mechanisms.'),('shadow-22.webp','自制网格关卡编辑器，用于快速调整场景与机制。','A custom grid-based editor for revising encounters and mechanisms.')],
     trailer='bEHjHlO8ooE', links=[('试玩游戏','Play the game','https://alexwwwu.itch.io/shadow-anchor')],
     sections=[
       ('设计问题','Design question','如何用规划而非反应速度，制造紧张感？','How can planning create tension?',
        '最初的方案允许玩家提前排队多回合行动，并获得额外行动点。但更长的行动序列让玩家同时追踪巡逻、路线和奖励，早期的一次变化也可能推翻后续计划。我把它收束为一个延迟生效的目的地：保留对未来的承诺，同时允许玩家在等待期间继续行动。',
        'The first concept let players queue future turns for bonus action points. Longer sequences made patrols, routes, and rewards harder to track, while one early change could invalidate later actions. I replaced the queue with a single delayed destination, preserving commitment while letting players act during the countdown.'),
       ('我的工作','My contribution','让同一条规则，逐步产生新的决策。','One mechanic, evolving decisions.',
        '我负责玩法与关卡设计、Unity 开发、测试和迭代，也制作了网格关卡编辑器。十二关按基础潜行、护盾、平台和机关组合逐步展开。传送不仅用于抵达目标，还可以与移动平台、护盾及多目标顺序结合，让等待的回合同时完成其他任务。',
        'I handled gameplay and level design, Unity development, playtesting, and revisions, and built a grid-based level editor. Twelve levels progress from basic stealth through shields, platforms, and combined mechanisms. Teleportation can coordinate with moving platforms or another encounter, letting the countdown overlap with useful actions.'),
       ('测试与迭代','Playtesting & iteration','调整失败的代价，也是在设计难度。','Design the cost of learning.',
        '两轮测试促成了几项关键调整：用关卡内提示替代独立操作说明，移除第二关的一名敌人，并替换过大的最终关卡。玩家在后期失败后要重复过长的流程，因此我缩小最终遭遇，并开放更多恢复路线，让失败后的理解有机会转化为进步。',
        'Two rounds of testing led to contextual tutorials, one fewer enemy in Level 2, and a replacement for the oversized final map. Late failures demanded too much repetition. I reduced the final encounter and opened recovery routes so players could apply what a failed attempt taught them.')]),
dict(id='jelly-battle', name='Totally Serious Jelly Battle', kind='digital', year='2026', engine='Unreal Engine 5',
     type=['果冻主题战斗模拟器','Jelly-themed battle simulator'], role=['单位 / 系统 / 部分关卡设计','Unit / System / Selected level design'],
     short=['预算之内的战术，碰撞之间的幽默。','Tactical budgets. Comedic collisions.'],
     intro=['在西山居 SEED 培训期间，与设计师和程序员合作完成的果冻主题战斗模拟原型。围绕单位选择、部署和弹性碰撞展开。','A jelly-themed battle simulator prototype built with designers and programmers during the SEED training program at Amazing Seasun Games, centered on unit selection, deployment, and bouncy collisions.'],
     cover='jelly-battle-cover.jpg',images=[],links=[],
     sections=[('我的工作','My contribution','用单位和配置构建战术选择。','Build tactical choices through units and placement.',
     '我参与单位与系统设计，设计大部分单位类型、配置单位数值，并制作两张地图及部分教程关卡。项目在约三周内以 Unreal Engine 5 完成可玩 Demo，探索有限预算下的单位组合与部署。',
     'I worked on unit and system design, designed most unit types, configured their statistics, and created two maps and selected tutorial levels. The team built a playable Unreal Engine 5 demo in about three weeks, exploring combinations and placement within a limited budget.'),
     ('开发反思','Development reflection','设计范围也需要共同决策。','Scope needs a shared decision process.',
     '团队从 Unity 2D 转向 Unreal 3D，并在开发中途将 roguelike 方向调整为预设关卡。这个过程让我更重视设计与程序之间对实现成本、核心目标和优先级的共同判断，也让我区分有测试依据的迭代与频繁改变方向。',
     'The team moved from 2D in Unity to 3D in Unreal and later replaced the roguelike direction with predefined levels. The experience sharpened my attention to shared decisions about implementation costs, core goals, and priorities, and to the distinction between test-led iteration and repeated changes in direction.')]),
dict(id='black-market', name='Black Market', kind='tabletop', year='2025–2026', engine='Tabletop',
     type=['竞争型卡牌桌游','Competitive card game'], role=['游戏设计','Game design'],
     short=['旋转一张牌，改变一桌人的机会。','Rotate a card. Change everyone’s opportunities.'],
     intro=['六个市场槽位、两枚骰子，以及朝向不同玩家的卡牌。一个为二人或四人设计的竞争型桌游，探索共享机会中的个人博弈。','Six market slots, two dice, and cards facing different players. A competitive game for two or four players about individual rivalry over shared opportunities.'],
     cover='black-0.webp', images=[('black-0.webp','共享市场与红黑资源卡。卡牌朝向决定购买权限。','The shared market and resource cards. Orientation determines access.'),('black-1.webp','实体原型的桌面测试。','Playtesting the physical prototype.')],
     links=[],
     sections=[
       ('设计问题','Design question','如何保留朝向机制，又减少记忆负担？','Preserve orientation. Reduce memorization.',
        '队友的早期原型使用塔罗牌的正逆位与多种独立效果。测试中，玩家难以记住效果，而过度简化又削弱了朝向的意义。我提出把朝向改为购买权限：只有面向自己一侧的明牌可以买，旋转卡牌就能转移机会。',
        'My teammate’s early Tarot prototypes used upright and reversed cards with many individual effects. Players struggled to remember them, but simplifying them away weakened orientation. I proposed making orientation a rule about purchasing access: only face-up cards facing your side are available to buy.'),
       ('我的工作','My contribution','与身边的人共享机会，却各自争取胜利。','Shared access. Individual competition.',
        '团队由两名游戏设计师与一名 UI 设计师组成。我提出最终版本，把朝向、六槽棋盘、骰子、资源与可购买能力结合起来。同侧玩家可以购买相同的牌，但各自计分；为自己准备机会，也可能让邻座先获利。',
        'Our team had two game designers and one UI designer. I proposed the final version combining orientation, a six-slot board, dice, resources, and purchasable abilities. Players on the same side share access but score individually, so preparing an opportunity for yourself may also benefit your neighbor.'),
       ('测试与迭代','Playtesting & iteration','让揭示信息成为值得做的选择。','Make revealing information worthwhile.',
        '早期测试里，玩家倾向于储存资源，等待别人先翻牌。我引入专门的翻转与旋转资源，减轻准备行动与购买之间的直接冲突，同时保留彩色资源也可用于准备的灵活性。团队共同测试，再讨论各版本的问题与调整。',
        'Early tests showed players saving resources and waiting for someone else to reveal a card. I introduced dedicated Flip & Rotate cards to reduce the conflict between preparing an opportunity and saving for a purchase, while keeping colored resources usable for preparation. We tested together and discussed revisions as a team.')]),
dict(id='tracezero', name='TraceZERO', kind='digital', year='2025', engine='Unity',
     type=['推箱子解谜','Box-pushing puzzle'], role=['游戏 / 关卡 / 叙事设计','Game / Level / Narrative design'],
     short=['在 0 和 1 之间，寻找被抹去的真相。','Find an erased truth between zero and one.'],
     intro=['在电脑内部移动、推动二进制方块，沿文件留下的线索追查 Project ZERO。用少量状态规则，构建空间推理与叙事探索。','Push binary boxes through a computer’s circuit-like spaces and follow a trail of files into Project ZERO. A small set of state-changing rules connects spatial reasoning with narrative discovery.'],
     cover='trace-0.webp', images=[('trace-6.webp','关卡设计布局：路线规划需要同时保留后续推箱子的站位。','A level layout that preserves the positions needed for later pushes.'),('trace-1.webp','TraceZERO 项目海报。','TraceZERO project poster.')],
     trailer='ySrHKwHnQQk', links=[('试玩游戏','Play the game','https://alexwwwu.itch.io/tracezero')],
     sections=[
       ('设计问题','Design question','让二进制成为规则，而不只是外观。','Make binary values part of play.',
        '玩家的形态决定能推动哪类方块；两个 1 方块可以合并为一个 0 方块。每次推动都同时改变空间和后续可用的交互。解谜因此不只考虑眼前的通路，还需要保留下一次推动所需的位置。',
        'The player’s form determines which boxes can be pushed; two 1 boxes merge into a single 0. Each push changes both the layout and the interactions available later. A solution must preserve the positions needed for future moves, not merely clear the immediate route.'),
       ('我的工作','My contribution','用新能力，重新理解熟悉的空间。','Revisit a familiar space with a new ability.',
        '三人团队中，我负责 0/1 交互规则、关卡与难度曲线，以及叙事。Gene 负责程序，Hanzi 负责视觉与美术。七关世界中，第三关与第五关共用地图；玩家在第四关获得新能力后返回，让同一空间呈现不同的解法。',
        'In our three-person team, I designed the binary interactions, levels, difficulty curve, and narrative. Gene programmed the game; Hanzi created its visuals and art. Levels 3 and 5 share a map, revisited after gaining a new ability in Level 4 so familiar space offers new solutions.'),
       ('测试与迭代','Playtesting & iteration','先让玩家读懂空间，再让规则提出挑战。','Make the space readable before challenging the player.',
        '测试发现地图边界与路线不够清晰。团队调整视觉线索以加强空间可读性，并把教程提示改为红色，使其从以白色和青色为主的环境中脱颖而出。文件叙事则把玩家的前进与调查逐步联系起来。',
        'Playtests revealed unclear boundaries and difficult-to-read routes. We adjusted visual cues and changed tutorial prompts to red to stand out from the white and cyan environment. The file trail connects progress through the puzzle world with the unfolding investigation.')]),
]

EMAIL_ZH = '1020050806@qq.com'
EMAIL_EN = 'qw2444@nyu.edu'
MAIL_ICON = '<svg viewBox="0 0 24 24" width="23" height="23" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="m3 6 9 7 9-7"/></svg>'

def email_link(icon=False, address=EMAIL_EN):
    if icon:
        return f'<a class="email-icon" href="mailto:{EMAIL_EN}" aria-label="Email {EMAIL_EN}" title="{EMAIL_EN}">{MAIL_ICON}</a>'
    return f'<a class="email-address" href="mailto:{address}" aria-label="{address}">{address}</a>'

def header(case=False):
    home='index.html' if case else ''
    project_links=''.join(f'<a href="{p["id"]}.html">{escape(p["name"])}</a>' for p in projects)
    return f'''<a class="skip" href="#main">{t('跳至内容','Skip to content')}</a><div class="site-header"><header class="header wrap"><a class="brand" href="index.html">Qicheng Wu</a><nav aria-label="Main navigation"><a href="{home}#about">{t('关于','About')}</a><div class="games-nav"><button class="games-toggle" type="button" aria-expanded="false" aria-controls="games-dropdown">{t('游戏','Games')}<svg class="menu-chevron" width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg></button><div class="games-dropdown" id="games-dropdown" hidden><a class="all-games" href="{home}#games">{t('全部作品','All games')}</a>{project_links}</div></div>{email_link(icon=True)}</nav></header></div>'''

def footer():
    return f'''<footer class="wrap footer"><a class="brand footer-brand" href="index.html">Qicheng Wu</a><div class="footer-emails">{email_link(address=EMAIL_EN)}{email_link(address=EMAIL_ZH)}</div><a class="back-top" href="#top">{t('返回顶部','Back to top')}</a></footer>'''

def document(title,body,case=False):
    style_version = hashlib.sha256((D/'style.css').read_bytes()).hexdigest()[:12]
    script_version = hashlib.sha256((D/'app.js').read_bytes()).hexdigest()[:12]
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#121315"><meta name="description" content="Qicheng Wu — Game design portfolio. Shadow Anchor, Black Market, TraceZERO, and experiments in systems, levels, and player choice."><title>{escape(title)} · Qicheng Wu</title><link rel="icon" href="assets/favicon.svg"><link rel="stylesheet" href="style.css?v={style_version}"><script src="app.js?v={script_version}" defer></script></head><body id="top">{header(case)}{body}{footer()}</body></html>'''

def card(p):
    if p['cover']:
        visual = f'<img src="assets/{p["cover"]}" alt="{escape(p["name"])} gameplay" loading="lazy">'
        art_cls = 'project-art jelly-cover' if p['id']=='jelly-battle' else 'project-art'
    else:
        visual = '<span class="type-card-title">TOTALLY SERIOUS<br>JELLY BATTLE</span>'
        art_cls = 'project-art type-card jelly-battle'
    return f'''<article class="project"><a class="{art_cls}" href="{p['id']}.html">{visual}<span class="art-label">{p['engine']} / {p['year']}</span><span class="open-label">{t('查看项目','View project')}</span></a><div class="project-info"><div class="eyebrow">{t(*p['type'])}</div><h3><a href="{p['id']}.html">{p['name']}</a></h3></div></article>'''

home=f'''<main id="main"><section class="about" id="about"><div class="wrap about-grid"><div><div class="eyebrow accent">{t('关于我','About')}</div>{t('邬玘承 Alex','Qicheng (Alex) Wu',tag='h1')}<div class="school">NYU SHANGHAI<br>{t('计算机科学 / 交互媒体艺术','Computer Science / Interactive Media Arts')}</div></div><div><h2>{t('我关心玩家为什么做出一个选择。','I’m interested in why players make a choice.')}</h2>{t('我的实践涵盖游戏系统、关卡、叙事与原型开发。在设计中，我关注少量规则如何产生丰富的互动，也通过观察玩家的理解、犹豫与尝试，重新审视自己的决定。','My practice spans game systems, levels, narrative, and prototyping. I explore how a small set of rules creates rich interactions, and use players’ understanding, hesitation, and experimentation to reconsider my own decisions.',tag='p',cls='muted')}<div class="skills"><span>Unity</span><span>Unreal Engine 5</span></div><div class="about-email">{email_link(address=EMAIL_EN)}{email_link(address=EMAIL_ZH)}</div></div></div></section><section class="games wrap" id="games"><h2>{t('游戏作品','Games')}</h2><div class="project-grid">{''.join(card(p) for p in projects)}</div></section></main>'''
(D/'index.html').write_text(document('Game Design Portfolio',home),encoding='utf-8')

for i,p in enumerate(projects):
    links=''.join(f'<a class="{"button" if j==0 else "outline-link"}" href="{url}" target="_blank" rel="noopener noreferrer">{t(zh,en)}</a>' for j,(zh,en,url) in enumerate(p['links']))
    backdrop=f'<img src="assets/{p["cover"]}" alt="" class="case-backdrop" aria-hidden="true">'
    trailer=p.get('trailer')
    lead=f'<div class="case-trailer"><iframe src="https://www.youtube.com/embed/{trailer}?rel=0&amp;playsinline=1" title="{escape(p["name"])} trailer" width="1280" height="720" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>' if trailer else ''
    project_links=f'<div class="case-links">{links}</div>' if links else ''
    sections=''
    for j,(zhlabel,enlabel,zhtitle,entitle,zhbody,enbody) in enumerate(p['sections']):
        image=''
        if j<len(p['images']):
            src,zhcap,encap=p['images'][j]
            image=f'<figure><img src="assets/{src}" alt="{escape(encap)}" loading="lazy"><figcaption>{t(zhcap,encap)}</figcaption></figure>'
        sections+=f'<section class="case-section"><div class="eyebrow accent">{t(zhlabel,enlabel)}</div><div><h2>{t(zhtitle,entitle)}</h2>{t(zhbody,enbody,tag="p",cls="case-copy")}{image}</div></section>'
    prevp=projects[(i-1)%len(projects)]
    nextp=projects[(i+1)%len(projects)]
    body=f'''<main id="main" class="case"><section class="case-hero">{backdrop}<div class="wrap case-hero-content"><a class="back" href="index.html#games">{t('全部作品','All projects')}</a><div class="case-intro"><div class="eyebrow accent">{t(*p['type'])}</div><h1>{p['name']}</h1>{t(*p['intro'],tag='p',cls='case-summary')}<div class="case-meta"><div><span>{t('我的职责','MY ROLE')}</span>{t(*p['role'],tag='p')}</div><div><span>{t('开发环境','ENVIRONMENT')}</span><p>{p['engine']}</p></div><div><span>{t('时间','YEAR')}</span><p>{p['year']}</p></div></div>{project_links}</div></div></section><div class="wrap case-content">{lead}<div class="case-sections">{sections}</div><nav class="project-navigation" aria-label="Project navigation"><a class="project-nav-link previous-project" href="{prevp['id']}.html" rel="prev"><span class="project-nav-label">PREVIOUS PROJECT</span><span class="project-nav-name">{prevp['name']}</span></a><a class="project-nav-link next-project" href="{nextp['id']}.html" rel="next"><span class="project-nav-label">NEXT PROJECT</span><span class="project-nav-name">{nextp['name']}</span></a></nav></div></main>'''
    (D/f'{p["id"]}.html').write_text(document(p['name'],body,True),encoding='utf-8')

(ROOT/'content.json').write_text(json.dumps(projects,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'Built index and {len(projects)} project pages.')

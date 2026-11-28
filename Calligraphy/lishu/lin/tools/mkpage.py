"""Make ../../../lishu-lin.html from kaishu.html (same practice engine, three steles).
Run from Calligraphy/:  python lishu/lin/tools/mkpage.py
"""
import re
s = open('kaishu.html', encoding='utf-8').read()

def rep(a, b, count=1):
    global s
    n = s.count(a)
    assert n == count, (n, a[:80])
    s = s.replace(a, b)

rep('<meta name="description" content="楷书入门 — 颜真卿《多宝塔碑》临帖课程：笔画、偏旁、结构、集字，循序渐进，用毛笔开心练字。">',
    '<meta name="description" content="隶书临帖 — 乙瑛碑入门、礼器碑练笔法、史晨碑品韵味。看范字，用毛笔在纸上写，开心练字，慢慢提高。">')
rep('<title>楷书 Kaishu · 颜体多宝塔临帖</title>', '<title>隶书临帖 · 乙瑛 礼器 史晨</title>')
rep('{ label: "楷书 Kaishu" }', '{ label: "隶书 Lishu", href: "lishu.html" },\n        { label: "临帖 Practice" }')
rep('<script src="kaishu/data.js"></script>', '<script src="lishu/lin/data.js"></script>')

# ── extra CSS: book tabs, guide ──
rep('    .credit { margin-top: 30px;', '''    .books { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin: 0 0 18px; }
    .book-tab {
      background: var(--card); border: 1px solid var(--line); border-radius: var(--radius); box-shadow: var(--shadow);
      padding: 12px 10px; text-align: center; transition: border-color .15s, transform .15s;
    }
    .book-tab:hover { transform: translateY(-2px); border-color: var(--seal); }
    .book-tab .bn { font-size: 1.15rem; letter-spacing: 3px; font-weight: 700; }
    .book-tab .bt { display: inline-block; font-size: .72rem; color: #fff; background: var(--ink-light); border-radius: 4px; padding: 1px 7px; margin: 4px 0 3px; }
    .book-tab .bm { display: block; font-size: .78rem; color: var(--ink-mid); line-height: 1.45; }
    .book-tab.on { border: 2px solid var(--seal); background: #fff; }
    .book-tab.on .bt { background: var(--seal); }
    .book-tab.soon { opacity: .7; }
    .book-about { background: var(--card); border: 1px solid var(--line); border-radius: var(--radius); padding: 12px 16px; margin-bottom: 14px; font-size: .88rem; color: var(--ink-mid); line-height: 1.7; }
    .book-about b { color: var(--ink); }
    details.guide { background: #fffaf0; border: 1px dashed var(--gold); border-radius: var(--radius); padding: 10px 16px; margin-bottom: 20px; font-size: .88rem; line-height: 1.75; color: var(--ink-mid); }
    details.guide summary { cursor: pointer; font-weight: 700; color: var(--ink); }
    details.guide h4 { margin: 10px 0 2px; color: var(--ink); font-size: .92rem; }
    details.guide ul { padding-left: 1.3em; }
    .soon-card { text-align: center; padding: 40px 20px; background: var(--card); border: 1px dashed var(--line); border-radius: var(--radius); color: var(--ink-mid); line-height: 1.8; }
    .soon-card .big { font-size: 2.4rem; }
    @media (max-width: 520px) { .books { gap: 6px; } .book-tab { padding: 10px 4px; } .book-tab .bm { font-size: .7rem; } }

    .credit { margin-top: 30px;''')

# ── status bar: no streak pressure → total days practised ──
rep('<span class="pill" title="连续练字天数">🔥 <b id="stStreak">0</b> 天</span>',
    '<span class="pill" title="一共练过几天（不用天天练，开心就好）">📅 写过 <b id="stStreak">0</b> 天</span>')

# ── map header ──
old_hero = s[s.index('      <header class="hero">'):s.index('      <button class="continue" id="contBtn">')]
rep(old_hero, '''      <header class="hero">
        <div class="seal">汉隶</div>
        <h1 class="serif">隶书临帖</h1>
        <p>先写《乙瑛》打基础，再写《礼器》练笔法，《史晨》养韵味。<br>看屏幕上的范字，用毛笔在纸上写；写好一遍点一下，写完给自己打星。不赶时间，开心最重要。</p>
      </header>
      <div class="books" id="books"></div>
      <div class="book-about" id="bookAbout"></div>
      <details class="guide" id="guide">
        <summary>🖌 第一次用毛笔写隶书？先看这里</summary>
        <h4>准备</h4>
        <ul>
          <li>笔：中号兼毫（如「大白云」）就好，写隶书用笔不用太尖。</li>
          <li>纸：先用米字格毛边纸，或可以反复写的水写布，不心疼。</li>
          <li>墨：现成的墨汁倒一点在碟子里。笔吸饱墨，再在碟边刮一刮。</li>
        </ul>
        <h4>姿势</h4>
        <ul>
          <li>坐直，纸放正，左手按纸。平板立在纸的上方或旁边，看得清范字。</li>
          <li>执笔：拇指、食指、中指捏住笔杆中部，笔杆竖直，手腕放松。</li>
        </ul>
        <h4>隶书的三个小秘诀</h4>
        <ul>
          <li><b>藏锋</b>：起笔先向反方向轻轻一逆（逆入），收笔回一下（回锋）。</li>
          <li><b>扁方</b>：字写得宽一点、矮一点，横画舒展。</li>
          <li><b>蚕头燕尾、雁不双飞</b>：一个字只有一笔带燕尾，它就是这个字最漂亮的一笔。</li>
        </ul>
        <h4>怎么练</h4>
        <ul>
          <li>每次写几个字就好：先看一看，用手指在空中比划，再下笔。</li>
          <li>写得不像没关系，和范字比一比，找到一个地方改进就很棒。</li>
          <li>不设时间、不比快慢。今天写得开心，明天还想写，就是最好的进步。</li>
        </ul>
      </details>
''')
rep('''        字帖：唐 颜真卿书《大唐西京千福寺多宝佛塔感应碑》（752 年），故宫博物院藏明拓本。<br>
        扫描图来自 <a href="https://commons.wikimedia.org/wiki/File:%E5%A4%9A%E5%AE%9D%E5%A1%94%E7%A2%91.%E5%94%90.%E9%A2%9C%E7%9C%9F%E5%8D%BF.%E4%B9%A6.%E6%98%8E%E6%8B%93%E6%9C%AC.%E6%95%85%E5%AE%AB%E5%8D%9A%E7%89%A9%E9%99%A2%E8%97%8F.pdf" target="_blank" rel="noopener">Wikimedia Commons</a>（公有领域），单字由本站切图。''',
    '''        <span id="creditText"></span> <a id="creditLink" target="_blank" rel="noopener">查看原拓</a>''')

# ── JS: books ──
rep('''    const UNITS = window.KAISHU_UNITS;
    const IMG = 'kaishu/img/';
    const KEY = 'kaishu_v1';''', '''    const BOOKS = window.LISHU_BOOKS;
    const KEY = 'lishu_lin_v1';
    const bookOf = id => BOOKS.find(b => b.id === String(id).split('-')[0]) || BOOKS[0];
    const imgOf = (l, c) => 'lishu/lin/' + bookOf(l.id).id + '/img/' + c.img;''')
rep('''    const LESSONS = [];
    UNITS.forEach((u, ui) => u.lessons.forEach(l => { l.unit = ui; l.no = LESSONS.length + 1; LESSONS.push(l); }));
    const byId = Object.fromEntries(LESSONS.map(l => [l.id, l]));''', '''    const LESSONS = [];        // all books; l.no / l.bi count within the book
    BOOKS.forEach((b, bi) => { let n = 0; b.lessons = []; b.units.forEach((u, ui) => u.lessons.forEach(l => {
      l.unit = ui; l.book = b; l.no = ++n; b.lessons.push(l); LESSONS.push(l); })); });
    const byId = Object.fromEntries(LESSONS.map(l => [l.id, l]));
    const curBook = () => BOOKS.find(b => b.id === S.settings.book) || BOOKS[0];''')
rep("      return { profiles: [a, b], cur: a.id, settings: { target: 3, unlockAll: false, grid: 'mi', ink: true } };",
    "      return { profiles: [a, b], cur: a.id, settings: { target: 3, unlockAll: true, grid: 'mi', ink: true, book: 'yiying' } };")
rep('''      if (S.settings.unlockAll || l.no === 1) return true;
      return lessonStats(LESSONS[l.no - 2]).done;''', '''      if (S.settings.unlockAll || l.no === 1) return true;
      return lessonStats(l.book.lessons[l.no - 2]).done;''')
rep("    function currentLesson() { return LESSONS.find(l => !lessonStats(l).done && unlocked(l)) || null; }",
    "    function currentLesson(b) { return (b || curBook()).lessons.find(l => !lessonStats(l).done && unlocked(l)) || null; }")
# streak -> number of days practised
rep('''    function streak() {
      const days = P().days; let n = 0; const d = new Date();
      if (!days[today()]) d.setDate(d.getDate() - 1);   // today not practised yet: count up to yesterday
      for (;;) {
        const k = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
        if (!days[k]) break; n++; d.setDate(d.getDate() - 1);
      }
      return n;
    }''', '''    function streak() { return Object.keys(P().days).length; }   // days practised in total, no pressure to keep a chain''')

# map rendering
rep('''    function renderMap() {
      const cur = currentLesson();''', '''    function renderBooks() {
      const B = curBook();
      $('books').innerHTML = BOOKS.map(b => {
        const done = b.lessons.filter(l => lessonStats(l).done).length;
        return '<button class="book-tab' + (b === B ? ' on' : '') + (b.lessons.length ? '' : ' soon') + '" data-b="' + b.id + '"><div class="bn serif">' + esc(b.name) +
          '</div><span class="bt">' + esc(b.tag) + '</span><span class="bm">' + esc(b.motto) + '</span>' +
          (b.lessons.length ? '<span class="bm">' + done + ' / ' + b.lessons.length + ' 课</span>' : '<span class="bm">准备中</span>') + '</button>';
      }).join('');
      $('books').querySelectorAll('.book-tab').forEach(t => t.onclick = () => { S.settings.book = t.dataset.b; save(); renderMap(); });
      $('bookAbout').innerHTML = '<b>' + esc(B.full) + '</b><br>' + esc(B.about);
      $('creditText').textContent = '字帖：' + B.credit;
      $('creditLink').href = B.link;
    }

    function renderMap() {
      renderBooks();
      const B = curBook(), UNITS = B.units;
      const cur = currentLesson(B);''')
rep("        $('contImg').src = IMG + cur.chars[0].img;", "        $('contImg').src = imgOf(cur, cur.chars[0]);")
rep('''      $('units').innerHTML = UNITS.map((u, ui) => {''', '''      if (!UNITS.length) {
        $('units').innerHTML = '<div class="soon-card"><div class="big serif">' + esc(B.name) + '</div>《' + esc(B.name) + '》的范字正在整理中。<br>' +
          '先把《乙瑛碑》写熟，笔法稳了再来写它，会更有收获。</div>';
        return;
      }
      $('units').innerHTML = UNITS.map((u, ui) => {''')
rep('''              '<div class="glyph"><img loading="lazy" src="' + IMG + l.chars[0].img + '" alt=""></div><b class="serif">' + esc(l.name) +''',
    '''              '<div class="glyph"><img loading="lazy" src="' + imgOf(l, l.chars[0]) + '" alt=""></div><b class="serif">' + esc(l.name) +''')
rep("        if (!unlocked(l)) { toast('先完成第 ' + (l.no - 1) + ' 课「' + LESSONS[l.no - 2].name + '」再来'); return; }",
    "        if (!unlocked(l)) { toast('先完成第 ' + (l.no - 1) + ' 课「' + l.book.lessons[l.no - 2].name + '」再来'); return; }")
# lesson page
rep('''      const u = UNITS[l.unit];
      $('lsDemo').src = IMG + l.chars[0].img;
      $('lsKick').textContent = u.title + ' · 第 ' + l.no + ' 课';''', '''      const u = l.book.units[l.unit];
      $('lsDemo').src = imgOf(l, l.chars[0]);
      $('lsKick').textContent = l.book.name + ' · ' + u.title + ' · 第 ' + l.no + ' 课';''')
rep('''        return '<button class="ch" data-i="' + i + '"><div class="im"><img loading="lazy" src="' + IMG + c.img + '" alt="' + esc(c.c) + '"></div>' +''',
    '''        return '<button class="ch" data-i="' + i + '"><div class="im"><img loading="lazy" src="' + imgOf(l, c) + '" alt="' + esc(c.c) + '"></div>' +''')
# practice
rep("      $('prTitle').textContent = '第 ' + l.no + ' 课 · ' + l.name + '（' + (i + 1) + '/' + l.chars.length + '）';",
    "      $('prTitle').textContent = l.book.name + ' 第 ' + l.no + ' 课 · ' + l.name + '（' + (i + 1) + '/' + l.chars.length + '）';")
rep("      $('prImg').src = IMG + c.img; $('prImg').alt = c.c;", "      $('prImg').src = imgOf(l, c); $('prImg').alt = c.c;")
rep("""      $('prMeta').innerHTML = '<b>' + esc(c.py) + '</b><br>' + (c.s !== c.c ? '简体「' + esc(c.s) + '」 · 碑上写作「' + esc(c.c) + '」' : '颜真卿《多宝塔碑》');""",
    """      $('prMeta').innerHTML = '<b>' + esc(c.py) + '</b><br>' + (c.s !== c.c ? '简体「' + esc(c.s) + '」 · 碑上写作「' + esc(c.c) + '」' : '汉《' + esc(l.book.name) + '》');""")
rep("      if (l.chars[i + 1]) { const im = new Image(); im.src = IMG + l.chars[i + 1].img; }",
    "      if (l.chars[i + 1]) { const im = new Image(); im.src = imgOf(l, l.chars[i + 1]); }")
rep("""        const modelImg = '<img class="model ' + (T.mode === 'over' ? 'red' : 'ink') + '" src="' + IMG + c.img + '" alt="">';""",
    """        const modelImg = '<img class="model ' + (T.mode === 'over' ? 'red' : 'ink') + '" src="' + imgOf(PR.l, c) + '" alt="">';""")
rep("    const PRAISE = ['写得真棒！', '笔笔有力！', '颜筋柳骨，渐入佳境！', '一笔一画，越写越好！', '坚持就是胜利！'];",
    "    const PRAISE = ['写得真棒！', '蚕头燕尾，有模有样！', '笔笔沉稳，越写越好！', '慢慢来，写得开心最重要！', '有汉隶的味道了！'];")
rep("""      const next = LESSONS[l.no];""", """      const next = l.book.lessons[l.no];""")
rep("""        (next ? '<br>下一课：' + esc(next.name) : '<br>全部课程都学完了，了不起！') + '</p>' +""",
    """        (next ? '<br>下一课：' + esc(next.name) : '<br>《' + esc(l.book.name) + '》全部写完了，了不起！') + '</p>' +""")
# settings: unlock text
rep("""'<div class="set-row"><span>全部解锁<small>不用按顺序，可以直接选任何一课</small></span>""",
    """'<div class="set-row"><span>自由选课<small>打开：任何一课都能直接写；关闭：按顺序一课一课解锁</small></span>""")
rep("""'<div class="set-row"><span>清空「' + esc(P().name) + '」的记录<small>星星和天数都会清零</small></span>""",
    """'<div class="set-row"><span>清空「' + esc(P().name) + '」的隶书记录<small>星星和天数都会清零</small></span>""")
# routing: lesson ids contain '-'
rep("      if ((m = h.match(/^#practice=([\\w]+)\\/(\\d+)/)) && byId[m[1]]) {", "      if ((m = h.match(/^#practice=([\\w-]+)\\/(\\d+)/)) && byId[m[1]]) {")
rep("      } else if ((m = h.match(/^#lesson=([\\w]+)/)) && byId[m[1]]) {", "      } else if ((m = h.match(/^#lesson=([\\w-]+)/)) && byId[m[1]]) {")
rep("""        if (!unlocked(l)) { go('#map', true); return; }
        PR = { l, i: Math.min(+m[2], l.chars.length - 1) };""", """        if (!unlocked(l)) { go('#map', true); return; }
        if (S.settings.book !== l.book.id) { S.settings.book = l.book.id; save(); }
        PR = { l, i: Math.min(+m[2], l.chars.length - 1) };""")
rep('<h1 class="serif">楷书入门</h1>', '<h1 class="serif">隶书临帖</h1>', 0) if '<h1 class="serif">楷书入门</h1>' not in s else None

# leftover references must be gone
for bad in ['KAISHU', 'kaishu', '多宝塔', 'IMG +', '颜体']:
    assert bad not in s, bad
open('lishu-lin.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))

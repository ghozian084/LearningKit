# Direct-teaching Board 1 for Grade 9 Topic 9 "Sequences, Surds and Sets" (5 meetings).
# Run: python3 .claude/skills/directteach/examples/g09_t09_sequences_surds_sets.py <repo>
# Exercise numbers are read from LP_CONFIG in lp.html, so the board always matches the lesson plan.
# Every numerical answer below was checked by computation. The numbers are new: nothing is taken from
# Task 1, Task 2 or the EASE Practice Paper (this file is public).
import os, re, sys
REPO = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
sys.path.insert(0, os.path.join(REPO, '.claude/skills/directteach/engine'))
from directteach import Board, S
DIR = os.path.join(REPO, 'dm/g09/t09-sequences-surds-and-sets')
with open(os.path.join(DIR, 'lp.html'), encoding='utf-8') as f:
    EX = {int(k): (c, e) for k, c, e in re.findall(r"^\s+(\d): \{ core: '([^']*)', ext: '([^']*)' \}", f.read(), re.M)}
assert sorted(EX) == [1, 2, 3, 4, 5]

b = Board('Board 1 - Sequences, Surds and Sets (Direct Teaching)',
          ['Overview', 'Sequences & nth term', 'Harder sequences & numbers', 'Surds & Task 1', 'Sets & Venn diagrams', 'Task 2 & review'])

def steps(*rows): return '<div class="steps">' + ''.join(S(a, t) for a, t in rows) + '</div>\n'
def q(t, step=False): return '<div class="question%s">%s</div>\n' % (' step' if step else '', t)
def fin(t): return '<span class="final">%s</span>' % t
def book(m, mins, tips, ext='Extended (after Core)'):
    b.slide(m, 'youdo', 'Textbook Practice', Board.youdo('Textbook', mins, ['🟢 <strong>Core:</strong> ' + EX[m][0], '🔵 <strong>%s:</strong> ' % ext + EX[m][1]] + tips), 'Questions &amp; Help', mins)
def qed(m, mins, note):
    b.slide(m, 'rev', 'QED Pack Q%d' % m, r"""<div class="rule purple"><h3><span class="badge bg-exit">QED</span> Check · %d min</h3><ul class="checklist"><li>Open <strong>Kit → Lesson Plan → Chapter 9 Guide → Meeting %d → QED Pack Q%d</strong>.</li><li>Work on your own.</li><li>%s</li></ul></div><div class="slide-timer" data-min="%d">%02d:00</div>""" % (mins, m, m, note, mins, mins), 'Common Mistakes', mins)
def task(m, k, books):
    b.slide(m, 'youdo', 'Task %d (graded)' % k, Board.youdo('Task %d' % k, 25, [
        r"""Your teacher opens <strong>Kit → Worksheet → Chapter 9 Tasks → Task %d</strong>.""" % k,
        r"""Check your version: <strong>A</strong> or <strong>B</strong>. Write it at the top of a new page.""",
        r"""Work on your own. Copy the step labels and show all your working.""",
        r"""🟢 (a)–(f) first (8 marks), then 🔵 (g)–(h) (2 marks).""", books]), 'Notices', 25)

# ---------- Venn diagrams ----------
def venn(t, w=250, names=('A', 'B'), shade=()):
    """Two-set Venn. t = texts (A only, both, B only, outside); shade = subset of 'a','ab','b','out'."""
    c = lambda x, fill: '<circle cx="%d" cy="85" r="55" %s/>' % (x, fill)
    A, B = 'M115,30 A55,55 0 1 0 115,140 A55,55 0 1 0 115,30 Z', 'M185,30 A55,55 0 1 0 185,140 A55,55 0 1 0 185,30 Z'
    y = 85; h = (55 ** 2 - 35 ** 2) ** .5; t1, t2 = y - h, y + h
    P = {'a': 'M150,%.1f A55,55 0 1 0 150,%.1f A55,55 0 0 1 150,%.1f Z' % (t1, t2, t1),
         'b': 'M150,%.1f A55,55 0 1 1 150,%.1f A55,55 0 0 0 150,%.1f Z' % (t1, t2, t1),
         'ab': 'M150,%.1f A55,55 0 0 1 150,%.1f A55,55 0 0 1 150,%.1f Z' % (t1, t2, t1),
         'out': 'M2,2 H298 V158 H2 Z M150,%.1f A55,55 0 1 0 150,%.1f A55,55 0 1 0 150,%.1f Z' % (t1, t2, t1)}
    s = '<svg viewBox="0 0 300 160" style="width: %dpx; height: %dpx; flex-shrink: 0;"><rect x="2" y="2" width="296" height="156" fill="#fff"/>' % (w, w * 160 // 300)
    s += ''.join('<path d="%s" fill="#90cdf4" fill-rule="evenodd"/>' % P[k] for k in shade)
    s += '<rect x="2" y="2" width="296" height="156" fill="none" stroke="#2d3748" stroke-width="2"/>' + c(115, 'fill="none" stroke="#2b6cb0" stroke-width="2.5"') + c(185, 'fill="none" stroke="#dd6b20" stroke-width="2.5"')
    s += '<text x="60" y="30" font-size="17" font-weight="bold" fill="#2b6cb0" text-anchor="middle">%s</text><text x="240" y="30" font-size="17" font-weight="bold" fill="#dd6b20" text-anchor="middle">%s</text><text x="284" y="24" font-size="15" text-anchor="middle">𝒰</text>' % names
    for x, yy, v in zip((88, 150, 212, 38), (91, 91, 91, 146), t):
        s += '<text x="%d" y="%d" font-size="16" font-weight="bold" text-anchor="middle">%s</text>' % (x, yy, v)
    return s + '</svg>'
VENN3 = r"""<svg viewBox="0 0 300 230" style="width: 270px; height: 207px; flex-shrink: 0;"><rect x="2" y="2" width="296" height="226" fill="#fff" stroke="#2d3748" stroke-width="2"/><g fill="none" stroke-width="2.5"><circle cx="118" cy="88" r="62" stroke="#2b6cb0"/><circle cx="182" cy="88" r="62" stroke="#dd6b20"/><circle cx="150" cy="142" r="62" stroke="#38a169"/></g><g font-size="17" font-weight="bold" text-anchor="middle"><text x="50" y="40" fill="#2b6cb0">M</text><text x="250" y="40" fill="#dd6b20">S</text><text x="222" y="195" fill="#38a169">E</text><g class="step"><text x="150" y="112">3</text><text x="150" y="64">5</text><text x="110" y="132">4</text><text x="190" y="132">3</text><text x="88" y="78">6</text><text x="212" y="78">4</text><text x="150" y="184">4</text><text x="35" y="212">6</text></g></g></svg>"""
# ROW: diagram first. ROW_R: working first, so the finished diagram is revealed after the steps.
ROW = '<div style="display: flex; gap: 16px; align-items: center;">%s<div style="flex: 1;">%s</div></div>\n'
ROW_R = '<div style="display: flex; gap: 16px; align-items: center;"><div style="flex: 1;">%s</div>%s</div>\n'

# ---------- overview ----------
b.title('Sequences, Surds &amp; Sets', 'Grade 9 Mathematics — Topic 9 · Board 1: Direct Teaching')
b.raw(0, '🗺️ Chapter Roadmap &amp; Success Criteria', r"""<table class="tbl">
<tr><th>Meeting</th><th>Topic</th><th>Key idea</th></tr>
<tr><td>1 (9.1)</td><td>Sequences &amp; the $n$th term</td><td>common difference $d$ → $dn + c$</td></tr>
<tr><td>2 (9.1–9.2)</td><td>Harder sequences, types of number</td><td>compare with $n^2$, $n^3$ · 🔵 differences</td></tr>
<tr><td>3 (9.3)</td><td>Surds · <strong>Task 1</strong></td><td>🔵 $\sqrt{ab} = \sqrt a \times \sqrt b$</td></tr>
<tr><td>4 (9.4)</td><td>Sets &amp; Venn diagrams</td><td>$\cup$ or · $\cap$ and · $'$ not</td></tr>
<tr><td>5 (9.4)</td><td><strong>Task 2</strong> · chapter review</td><td>equation from the total</td></tr></table>
<div class="content-box mini"><h3><span class="badge bg-exit">WILT</span> I can…</h3><p>① find and use an $n$th term ② name types of number ③ estimate roots (🔵 simplify surds) ④ read and shade Venn diagrams ⑤ solve a Venn problem with an unknown $x$.</p></div>
<div class="tip">📅 No chapter test: Chapters 9 and 10 are in <strong>EASE, 25–29 January</strong>.</div>""")

# ================= MEETING 1 =================
b.slide(1, 'lec', 'The Stupas of Borobudur', r"""<div class="content-box"><h3><span class="badge bg-hook">Hook</span> 🛕</h3><p>The three circular terraces have <strong>32, 24, 16</strong> stupas. What is the rule? How many would a fourth terrace have?</p></div>
<div class="steps">""" + S('Rule', r"""subtract 8 each time → fourth terrace: """ + fin('8')) + r"""</div>
<div class="rule step"><h3>Two kinds of rule</h3><p><strong>Term-to-term:</strong> how to get the next term, e.g. "add 3".</p><p><strong>Position-to-term ($n$th term):</strong> a formula for any term; $n$ is the position.</p></div>
<div class="tip step">💡 To find the 100th term, which rule is faster? The $n$th term: just put $n = 100$.</div>""", 'Notes')
b.slide(1, 'lec', 'The nth Term of a Linear Sequence', r"""<div class="rule"><h3>Constant difference $d$ → $n$th term $= dn + c$</h3><p>① Find the difference $d$. &nbsp; ② Write $dn$. &nbsp; ③ Compare $dn$ with the sequence to find $c$.</p></div>
<div class="rule purple step"><h3>Special sequences</h3><p>Square: $1, 4, 9, 16, \dots = n^2$</p><p>Cube: $1, 8, 27, 64, \dots = n^3$</p><p>Triangle: $1, 3, 6, 10, \dots = \frac{n(n+1)}{2}$</p></div>
<div class="warn step">⚠️ "Add 3" does <strong>not</strong> give $n + 3$. It gives $3n + \dots$: the difference multiplies $n$.</div>""", 'Notes')
b.slide(1, 'ido', 'Example 1 · Find the nth Term', q(r"""$5, \; 8, \; 11, \; 14, \dots$ &nbsp; Find the $n$th term and the 100th term.""") + steps(
    ('Difference', r"""$+3$ each time, so start with $3n$"""),
    ('Compare', r"""$3n$: $3, 6, 9, 12$ → add 2 to reach $5, 8, 11, 14$"""),
    ('Answer', fin(r"""$n$th term $= 3n + 2$""")),
    ('Check', r"""$n = 4$: $3 \times 4 + 2 = 14$ ✔"""),
    ('100th', r"""$3 \times 100 + 2 = $ """ + fin('302'))))
b.slide(1, 'ido', 'Example 2 · Is It a Term? Going Down', q(r"""Is 100 a term of the sequence $4n - 3$?""") + steps(
    ('Equation', r"""$4n - 3 = 100 \Rightarrow 4n = 103 \Rightarrow n = 25.75$"""),
    ('Answer', fin('No') + r""" &nbsp; $n$ must be a whole number.""")) + q(r"""Find the $n$th term of $20, \; 17, \; 14, \; 11, \dots$""", True) + steps(
    ('Difference', r"""$-3$, so start with $-3n$: $-3, -6, -9, -12$"""),
    ('Compare', r"""add 23 → """ + fin(r"""$23 - 3n$"""))))
b.slide(1, 'wedo', 'Mini-Whiteboards', r"""<div class="content-box"><p>✍️ Boards up on <strong>3 – 2 – 1</strong>!</p></div>
""" + q(r"""(a) $9, 15, 21, 27, \dots$ &nbsp; Next two terms? $n$th term?""") + steps(('(a)', fin('33, 39') + ' &nbsp; ' + fin('$6n + 3$')))
    + q(r"""(b) $30, 26, 22, 18, \dots$ &nbsp; $n$th term?""") + steps(('(b)', fin('$34 - 4n$')))
    + q(r"""(c) Is 85 a term of $6n + 3$?""") + steps(('(c)', r"""$6n = 82$, $n = 13.67$ → """ + fin('No')))
    + q(r"""(d) Find the 10th triangle number.""") + steps(('(d)', r"""$\frac{10 \times 11}{2} = $ """ + fin('55'))), 'Common Mistakes')
book(1, 30, [r"""Check every $n$th term with $n = 1$ and $n = 2$.""", r"""Mark with the back of the book. Circle questions to ask."""])
qed(1, 15, 'Exit ticket: explain to yourself why the difference goes in front of $n$.')

# ================= MEETING 2 =================
b.slide(2, 'lec', 'What Kind of Sequence?', r"""<div class="content-box"><h3><span class="badge bg-hook">Hook</span> 🧵</h3><p>A Kawung batik motif splits into 2, then 4, then 8 repeats. Is the difference constant?</p></div>
<div class="rule step"><h3>Look at the differences</h3><table class="tbl"><tr><th>What is constant?</th><th>Type</th><th>Example</th></tr>
<tr class="step"><td>1st difference</td><td>linear</td><td>$7, 11, 15, 19$ → $4n + 3$</td></tr>
<tr class="step"><td>2nd difference</td><td>quadratic</td><td>$2, 6, 12, 20$ → $n^2 + n$</td></tr>
<tr class="step"><td>3rd difference</td><td>cubic</td><td>$0, 7, 26, 63$ → $n^3 - 1$</td></tr>
<tr class="step"><td>ratio (multiply)</td><td>exponential</td><td>$3, 6, 12, 24$ → $3 \times 2^{n-1}$</td></tr></table></div>
<div class="tip step">💡 The Kawung motif multiplies by 2 each time: $2, 4, 8, \dots = 2^n$.</div>""", 'Difference Table')
b.slide(2, 'lec', 'Types of Number', r"""<table class="tbl">
<tr><td><strong>Natural / integer</strong></td><td class="step">$1, 2, 3, \dots$ / $\dots, -2, -1, 0, 1, 2, \dots$</td></tr>
<tr><td><strong>Prime</strong></td><td class="step">exactly two factors: $2, 3, 5, 7, 11, \dots$</td></tr>
<tr><td><strong>Reciprocal</strong></td><td class="step">1 ÷ the number: reciprocal of $\frac34$ is $\frac43$</td></tr>
<tr><td><strong>Rational</strong></td><td class="step">can be written as a fraction $\frac ab$: $\;0.25$, $\;-3$, $\;\sqrt{16}$</td></tr>
<tr><td><strong>Irrational</strong></td><td class="step">cannot be written as a fraction: $\;\sqrt2$, $\;\pi$</td></tr></table>
<div class="content-box step"><p>🤔 Is 1 a square? A cube? A triangle number? A prime?</p></div>
<div class="steps">""" + S('Answer', r"""square ✔ · cube ✔ · triangle ✔ · prime ✘ (it has only one factor)""") + r"""</div>""", 'Notes')
b.slide(2, 'ido', 'Example 1 · Compare with n² and n³ 🟢', q(r"""Find the $n$th term of $6, \; 9, \; 14, \; 21, \; 30, \dots$""") + steps(
    ('Differences', r"""$3, 5, 7, 9$ → second difference 2, so use $n^2$"""),
    ('Compare', r"""$n^2$: $1, 4, 9, 16, 25$ → add 5"""),
    ('Answer', fin('$n^2 + 5$'))) + q(r"""Find the $n$th term of $0, \; 7, \; 26, \; 63, \dots$""", True) + steps(
    ('Compare', r"""$n^3$: $1, 8, 27, 64$ → subtract 1"""),
    ('Answer', fin('$n^3 - 1$'))))
b.slide(2, 'ido', 'Example 2 · Method of Differences 🔵', q(r"""Find $T_n$ for $5, \; 11, \; 21, \; 35, \dots$""") + steps(
    ('1st', r"""$6, \; 10, \; 14$"""),
    ('2nd', r"""$4, \; 4$ → constant, so $T_n = an^2 + \dots$ with $a = \frac42 = 2$"""),
    ('Compare', r"""$2n^2$: $2, 8, 18, 32$ → the remainder is $3, 3, 3, 3$"""),
    ('Answer', fin('$T_n = 2n^2 + 3$'))) + q(r"""Find $T_n$ for $5, \; 10, \; 20, \; 40, \dots$""", True) + steps(
    ('Ratio', r"""$\times 2$ each time, first term 5 → """ + fin(r"""$T_n = 5 \times 2^{n-1}$""")))
    + r"""<div class="warn step">⚠️ Halve the second difference: $a = 2$ here, not 4.</div>""")
b.slide(2, 'wedo', 'Mini-Whiteboards', q(r"""(a) 🟢 $3, 6, 11, 18, 27, \dots$ &nbsp; $n$th term?""") + steps(('(a)', r"""$n^2$ and add 2 → """ + fin('$n^2 + 2$')))
    + q(r"""(b) 🟢 $3, 10, 29, 66, \dots$ &nbsp; $n$th term?""") + steps(('(b)', r"""$n^3$ and add 2 → """ + fin('$n^3 + 2$')))
    + q(r"""(c) 🟢 Rational or irrational: $0.7$, $\sqrt{49}$, $\sqrt{10}$?""") + steps(('(c)', r"""$0.7 = \frac7{10}$ and $\sqrt{49} = 7$: """ + fin('rational') + r""" &nbsp; $\sqrt{10}$: """ + fin('irrational')))
    + q(r"""(d) 🔵 $5, 12, 21, 32, \dots$ &nbsp; $n$th term?""") + steps(('(d)', r"""take away $n^2$: $4, 8, 12, 16 = 4n$ → """ + fin('$n^2 + 4n$'))), 'Common Mistakes')
book(2, 40, [r"""Paired relay: one solves, one checks and says <strong>why</strong>. Then swap."""])
qed(2, 15, 'Check each answer with $n = 1$ and $n = 2$.')

# ================= MEETING 3 =================
b.slide(3, 'lec', 'The Batik Diagonal', r"""<div class="content-box"><h3><span class="badge bg-hook">Hook</span> 📐</h3><p>A batik cloth is 1 m by 1 m. How long is the diagonal? Then open <strong>Interactive Media 2</strong>: true or false?</p></div>
<div class="steps">""" + S('Diagonal', r"""$\sqrt{1^2 + 1^2} = \sqrt2 \approx 1.414$ m. The decimal never ends and never repeats.""") + r"""</div>
<div class="rule step"><h3>🟢 Square roots</h3><p>For a whole number $n$, $\sqrt n$ is <strong>irrational</strong> unless $n$ is a square number.</p><p>To estimate $\sqrt n$, find the square numbers on each side of $n$.</p></div>
<div class="content-box step"><p style="text-align: center;"><strong>Squares:</strong> 1 · 4 · 9 · 16 · 25 · 36 · 49 · 64 · 81 · 100 · 121 · 144</p></div>""", 'Notes')
b.slide(3, 'lec', 'Surd Rules 🔵', r"""<div class="rule"><h3>Simplify</h3><p>$\sqrt{ab} = \sqrt a \times \sqrt b$ &nbsp; Take out the largest square factor:</p><p>$\sqrt{28} = \sqrt4 \times \sqrt7 = 2\sqrt7$</p></div>
<div class="rule purple step"><h3>Add and subtract</h3><p>Only the same surd: $5\sqrt7 + 2\sqrt7 = 7\sqrt7$</p></div>
<div class="rule orange step"><h3>Rationalise the denominator</h3><p>$\frac{a}{\sqrt b}$: multiply top and bottom by $\sqrt b$</p><p>$\frac{a}{b - \sqrt c}$: multiply top and bottom by $b + \sqrt c$</p></div>
<div class="warn step">⚠️ $\sqrt{a + b} \ne \sqrt a + \sqrt b$</div>""", 'Notes')
b.slide(3, 'ido', 'Example 1 · Estimate a Root 🟢', q(r"""Between which two integers does $\sqrt{50}$ lie?""") + steps(
    ('Squares', r"""$7^2 = 49$ and $8^2 = 64$"""),
    ('Compare', r"""$49 < 50 < 64$"""),
    ('Answer', fin(r"""$7 < \sqrt{50} < 8$""") + r""" &nbsp; (very close to 7)""")) + q(r"""Rational or irrational: $\sqrt{81}$ and $\sqrt{90}$?""", True) + steps(
    ('Check', r"""81 is a square number: $\sqrt{81} = 9$ → """ + fin('rational')),
    ('Check', r"""90 is not a square number → """ + fin('irrational'))))
b.slide(3, 'ido', 'Example 2 · Simplify and Expand 🔵', q(r"""Simplify $\sqrt{125} - \sqrt{45}$""") + steps(
    ('Squares', r"""$\sqrt{25}\sqrt5 - \sqrt9\sqrt5 = 5\sqrt5 - 3\sqrt5$"""),
    ('Answer', fin(r"""$2\sqrt5$"""))) + q(r"""Expand and simplify $(2 + \sqrt3)(5 - \sqrt3)$""", True) + steps(
    ('Expand', r"""$10 - 2\sqrt3 + 5\sqrt3 - 3$ &nbsp; since $\sqrt3 \times \sqrt3 = 3$"""),
    ('Answer', fin(r"""$7 + 3\sqrt3$"""))))
b.slide(3, 'ido', 'Example 3 · Rationalise 🔵', q(r"""$\dfrac{10}{\sqrt5}$""") + steps(
    ('Multiply', r"""$\frac{10}{\sqrt5} \times \frac{\sqrt5}{\sqrt5} = \frac{10\sqrt5}{5} = $ """ + fin(r"""$2\sqrt5$"""))) + q(r"""$\dfrac{6}{4 - \sqrt{10}}$""", True) + steps(
    ('Multiply', r"""top and bottom by $4 + \sqrt{10}$"""),
    ('Bottom', r"""$(4 - \sqrt{10})(4 + \sqrt{10}) = 16 - 10 = 6$"""),
    ('Answer', r"""$\frac{6(4 + \sqrt{10})}{6} = $ """ + fin(r"""$4 + \sqrt{10}$"""))))
b.slide(3, 'wedo', 'Spot the Mistake (5 min)', r"""<div class="content-box"><p>🔎 Each line has <strong>one</strong> mistake. Find it and correct it. Boards up on <strong>3 – 2 – 1</strong>!</p></div>
""" + q(r"""(a) 🟢 $\sqrt{60}$ lies between 6 and 7""") + steps(('(a)', r"""$49 < 60 < 64$ → """ + fin('between 7 and 8')))
    + q(r"""(b) 🔵 $\sqrt{12} = 4\sqrt3$""") + steps(('(b)', r"""$\sqrt4 \times \sqrt3 = $ """ + fin(r"""$2\sqrt3$""")))
    + q(r"""(c) 🔵 $2\sqrt3 \times 4\sqrt3 = 8\sqrt3$""") + steps(('(c)', r"""$8 \times \sqrt3 \times \sqrt3 = 8 \times 3 = $ """ + fin('24'))), 'Corrections')
book(3, 20, [r"""🟢 Show both squares: $a^2 &lt; n &lt; b^2$.""", r"""🔵 Look for the <strong>largest</strong> square factor.""", r"""Tick ✓ or ? next to each answer to show how sure you are."""], 'Extended (start here)')
task(3, 1, 'Hand in your exercise book at the end of the lesson.')
qed(3, 10, 'Hand in your Task 1 exercise book before you leave.')

# ================= MEETING 4 =================
b.slide(4, 'lec', 'The Club Survey', r"""<div class="content-box"><h3><span class="badge bg-hook">Hook</span> 🥋🎶</h3><p>Stand up if you join <strong>Pencak Silat (S)</strong>. Now <strong>Angklung (A)</strong>. Where do we put students who join both? Neither?</p></div>
""" + ROW % (venn(('S only', 'both', 'A only', 'neither'), 330, ('S', 'A')), r"""<div class="rule step"><h3>Read the diagram</h3><p>Everyone in $S$ = "S only" <strong>+</strong> "both".</p><p>Exactly one club = "S only" + "A only".</p></div>""")
    + r"""<div class="warn step">⚠️ $n(S)$ includes the centre. It is not only the "S only" part.</div>""", 'Our Class Survey')
b.slide(4, 'lec', 'Set Notation', r"""<table class="tbl"><tr><th>Symbol</th><th>Meaning</th></tr>
<tr><td>$\mathscr{U}$ &nbsp;·&nbsp; $n(A)$</td><td class="step">the universal set (everything) · how many elements in $A$</td></tr>
<tr><td>$A \cup B$</td><td class="step">union: in $A$ <strong>or</strong> $B$ or both (gabungan)</td></tr>
<tr><td>$A \cap B$</td><td class="step">intersection: in $A$ <strong>and</strong> $B$ (irisan)</td></tr>
<tr><td>$A'$</td><td class="step">complement: <strong>not</strong> in $A$ (komplemen)</td></tr>
<tr><td>$\{x \mid 2 \le x \le 9\}$</td><td class="step">all $x$ from 2 to 9, including 2 and 9</td></tr>
<tr><td>🔵 $\in$, $\notin$ &nbsp;·&nbsp; $\varnothing$</td><td class="step">is / is not an element of · the empty set</td></tr>
<tr><td>🔵 $\subseteq$, $\not\subseteq$</td><td class="step">is / is not a subset of</td></tr></table>
<div class="content-box step"><p>🤔 Is $A'$ the same as "not in $A \cap B$"? Shade both and compare.</p></div>""", 'Shade and Compare')
b.slide(4, 'ido', 'Example 1 · List and Draw', q(r"""$\mathscr{U} = \{1, 2, \dots, 10\}$, &nbsp; $A = \{\text{square numbers}\}$, &nbsp; $B = \{\text{factors of } 8\}$""") + ROW_R % (steps(
    ('List', r"""$A = \{1, 4, 9\}$, $B = \{1, 2, 4, 8\}$"""),
    ('And', r"""$A \cap B = $ """ + fin(r"""$\{1, 4\}$""")),
    ('Or', r"""$A \cup B = $ """ + fin(r"""$\{1, 2, 4, 8, 9\}$""")),
    ('Count', r"""$n(A \cup B) = $ """ + fin('5')),
    ('Not', r"""$(A \cup B)' = $ """ + fin(r"""$\{3, 5, 6, 7, 10\}$"""))),
    '<div class="step">' + venn(('9', '1, 4', '2, 8', '3,5,6,7,10'), 300).replace('x="38" y="146"', 'x="56" y="150"') + '</div>') + r"""<div class="warn step">⚠️ Write each element once: 1 and 4 are not repeated in $A \cup B$.</div>""")
b.slide(4, 'ido', 'Example 2 · An Unknown x', q(r"""40 students: 22 play futsal, 17 play badminton, 8 play neither. How many play both?""") + ROW % (
    '<div class="step">' + venn(('22 − x', 'x', '17 − x', '8'), 290, ('F', 'B')) + '</div>', steps(
    ('Equation', r"""$(22 - x) + x + (17 - x) + 8 = 40$"""),
    ('Simplify', r"""$47 - x = 40$"""),
    ('Answer', fin('$x = 7$') + ' play both'))) + steps(('Check', r"""$15 + 7 + 10 + 8 = 40$ ✔""")) + r"""<div class="tip step">💡 Centre first ($x$), then the "only" parts, then the outside. The total gives the equation.</div>""")
b.slide(4, 'ido', 'Example 3 · Three Sets 🔵', q(r"""35 students: $M$ 18, $S$ 15, $E$ 14. $M \cap S$ 8, $S \cap E$ 6, $M \cap E$ 7, all three 3. How many are in none?""") + ROW_R % (steps(
    ('Centre', r"""$n(M \cap S \cap E) = 3$"""),
    ('Overlaps', r"""$8 - 3 = 5$, &nbsp; $7 - 3 = 4$, &nbsp; $6 - 3 = 3$"""),
    ('M only', r"""$18 - 12 = 6$"""), ('S only', r"""$15 - 11 = 4$"""), ('E only', r"""$14 - 10 = 4$"""),
    ('None', r"""$35 - 29 = $ """ + fin('6'))), VENN3))
b.slide(4, 'wedo', 'Shading Rounds', r"""<div class="content-box"><p>✍️ Draw two circles and shade. Boards up on <strong>3 – 2 – 1</strong>!</p></div>
<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px 16px; justify-items: center;">
""" + ''.join('<div>%s<div class="step" style="text-align: center; margin-top: 4px;">%s</div></div>\n' % (q(t), venn(('',) * 4, 235, shade=s)) for t, s in ((r"""(a) $A \cap B'$""", ('a',)), (r"""(b) $(A \cup B)'$""", ('out',)), (r"""(c) $A' \cap B$""", ('b',)), (r"""(d) $A'$""", ('b', 'out')))) + '</div>', 'Common Mistakes')
b.slide(4, 'wedo', 'Mini-Whiteboards', q(r"""(a) 🟢 $A = \{x \mid x \text{ is an integer}, \; 3 \le x \le 8\}$. Find $n(A)$.""") + steps(('(a)', r"""$\{3, 4, 5, 6, 7, 8\}$ → """ + fin('6')))
    + q(r"""(b) 🟢 36 students: 20 like bakso, 19 like sate, 5 like neither. How many like both?""") + steps(('(b)', r"""$20 + 19 - x + 5 = 36 \Rightarrow 44 - x = 36 \Rightarrow $ """ + fin('$x = 8$')))
    + q(r"""(c) 🔵 True or false: $\{2, 4\} \subseteq \{1, 2, 3, 4\}$ &nbsp; and &nbsp; $9 \in \{\text{primes}\}$""") + steps(('(c)', fin('true') + ' &nbsp; ' + fin('false') + r""" &nbsp; ($9 = 3 \times 3$)""")), 'Common Mistakes')
book(4, 30, [r"""Draw the Venn diagram first, then answer.""", r"""Word problem: call the centre $x$ and use the total."""])
qed(4, 15, 'For each word problem, check that all regions add up to the total.')

# ================= MEETING 5 =================
b.slide(5, 'lec', 'Period 1 · Shade the Venn, then Recap', r"""<div class="content-box"><h3><span class="badge bg-hook">8 min</span> 🎯 Interactive Media 3: Shade the Venn</h3><p>Predict first, then check. Who can get five correct in a row?</p></div>
<div class="rule"><h3>Recap: Venn word problems</h3><ul class="checklist"><li class="step">① Draw the diagram. Put $x$ in the centre.</li><li class="step">② "Only" parts: the set total <strong>minus</strong> $x$.</li><li class="step">③ Put "neither" outside.</li><li class="step">④ All regions add up to the total → solve the equation.</li><li class="step">⑤ Check: add your numbers again.</li></ul></div>""", 'Recap')
b.slide(5, 'wedo', 'One Problem Before the Task', q(r"""25 people: 14 drink tea, 12 drink coffee, 3 drink neither. Find $x$, the number who drink both.""") + ROW % (
    '<div class="step">' + venn(('14 − x', 'x', '12 − x', '3'), 290, ('T', 'C')) + '</div>', steps(
    ('Equation', r"""$14 + 12 - x + 3 = 25$"""),
    ('Solve', r"""$29 - x = 25 \Rightarrow $ """ + fin('$x = 4$')),
    ('Check', r"""$10 + 4 + 8 + 3 = 25$ ✔"""))), 'Student Working')
task(5, 2, 'Hand in your exercise book at the end of Period 1.')
qed(5, 15, 'Period 2 is a chapter review. It is <strong>not graded</strong>.')
FIX = [(r"""$4, 9, 14, 19, \dots$ → $n + 5$""", r"""$5n - 1$: the difference multiplies $n$"""),
       (r"""$n^2$ when $n = 5$ is $10$""", r"""$5 \times 5 = 25$"""),
       (r"""$\sqrt{36 + 64} = 6 + 8 = 14$""", r"""$\sqrt{100} = 10$: add first"""),
       (r"""$\sqrt{40}$ is between 5 and 6""", r"""$36 < 40 < 49$: between 6 and 7"""),
       (r"""$n(A)$ means "A only" """, r"""$n(A)$ = "A only" + "both" """),
       (r"""$A \cup B$ means "in both" """, r"""$\cup$ is <strong>or</strong>; $\cap$ is <strong>and</strong>""")]
b.slide(5, 'rev', 'Common Mistakes: Fix Them!', r"""<div class="content-box"><p>🔎 Every line is <strong>wrong</strong>. What is the correct version? Then fix the mistakes from our QED results.</p></div>
<table class="tbl"><tr><th>❌ Wrong</th><th>✔ Correct</th></tr>""" + ''.join('<tr><td style="width: 45%%;">%s</td><td class="step answer">%s</td></tr>' % x for x in FIX) + '</table>', 'From Our QED Results')
book(5, 10, [r"""Mixed practice: not graded. Check your own answers."""], 'Extended')
b.slide(5, 'rev', 'Reflection and EASE', r"""<div class="rule green"><h3><span class="badge bg-exit">5 min</span> Look back at Chapter 9</h3><ul class="checklist"><li>Fist to five: how interesting was this chapter (1–5)?</li><li>Write <strong>one topic</strong> you will revise: sequences · types of number · surds · sets.</li></ul></div>
<div class="content-box"><h3>📅 EASE Common Assessment: 25–29 January</h3><p>Chapters 9 and 10. Practice at home is optional: see the <strong>Chapter 9 Guide</strong> and the <strong>EASE Practice Paper</strong>.</p></div>
<div class="slide-timer" data-min="5">05:00</div>""", 'My Revision Topic', 5)

out = os.path.join(DIR, 'bd-01.html')
print('slides', b.build(out), '->', out)

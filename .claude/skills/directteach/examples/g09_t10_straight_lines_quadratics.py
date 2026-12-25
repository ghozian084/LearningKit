# Direct-teaching Board 1 for Grade 9 Topic 10 "Straight Lines and Quadratic Equations" (4 meetings).
# Run: python3 .claude/skills/directteach/examples/g09_t10_straight_lines_quadratics.py <repo>
# Exercise numbers are read from LP_CONFIG in lp.html, so the board always matches the lesson plan.
# The checks at the top compute every numerical answer. The numbers are new or come from the lesson plan's own
# teaching steps: nothing is taken from the Task or the EASE Practice Paper, and the exit ticket has no answer
# (this file is public).
import os, re, sys
from fractions import Fraction as F
REPO = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
sys.path.insert(0, os.path.join(REPO, '.claude/skills/directteach/engine'))
from directteach import Board, S
DIR = os.path.join(REPO, 'dm/g09/t10-straight-lines-and-quadratic-equations')
with open(os.path.join(DIR, 'lp.html'), encoding='utf-8') as f:
    EX = {k: (c, e) for k, c, e in re.findall(r"^\s+'(\w+)':\s+\{ core: '([^']*)', ext: '([^']*)' \}", f.read(), re.M)}
assert sorted(EX) == ['1', '2a', '2b', '3', '4']

# ---------- answer checks ----------
def line(p, r):
    m = F(r[1] - p[1], r[0] - p[0]); return m, p[1] - m * p[0]
def mid(p, r): return F(p[0] + r[0], 2), F(p[1] + r[1], 2)
def mul(a, b): return (a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[1] * b[1])   # (ax+b)(cx+d)
def root(c, x): return c[0] * x * x + c[1] * x + c[2] == 0
assert line((2, 13), (4, 18)) == (F(5, 2), 8) and F(5, 2) * 6 + 8 == 23
assert line((0, -2), (2, 1)) == (F(3, 2), -2) and line((0, 5), (2, 1)) == (-2, 5)
assert line((2, 1), (5, 10)) == (3, -5) and line((-1, 8), (3, 0)) == (-2, 6)
assert mid((-2, 1), (6, 5)) == (2, 3) and mid((3, 6), (9, 12)) == (6, 9)
assert line((0, 4), (5, 2)) == (F(-2, 5), 4)                      # 2x + 5y = 20
assert line((0, 6), (8, 0)) == (F(-3, 4), 6) and F(-3, 4) * F(4, 3) == -1   # 3x + 4y = 24
assert line((0, 1), (4, 9))[0] == 2 and mid((0, 1), (4, 9)) == (2, 5) and 5 == F(-1, 2) * 2 + 6
assert mul((1, 3), (1, 5)) == (1, 8, 15) and mul((1, -7), (1, 6)) == (1, -1, -42)
assert mul((1, 2), (1, -9)) == (1, -7, -18) and mul((3, -2), (1, 5)) == (3, 13, -10) and mul((1, 5), (1, 5)) == (1, 10, 25)
assert mul((1, 6), (1, 4)) == (1, 10, 24) and mul((1, 7), (1, 2)) == (1, 9, 14) and mul((1, -4), (1, -5)) == (1, -9, 20) and mul((1, -8), (1, -8)) == (1, -16, 64)
assert 3 * 4 - 12 == 0 and -2 * 4 + 8 == 0 and F(1, 2) * 6 - 3 == 0 and 2 * 2 - 4 == 0
assert mul((1, 4), (1, 5)) == (1, 9, 20) and mul((1, -5), (1, 3)) == (1, -2, -15) and mul((1, -9), (1, 9)) == (1, 0, -81)
assert mul((1, -2), (1, -7)) == (1, -9, 14) and mul((1, 5), (1, -2)) == (1, 3, -10) and root((1, 3, -10), -5) and root((1, 3, -10), 2)
assert mul((1, -6), (1, -7)) == (1, -13, 42) and mul((1, 3), (1, -2)) == (1, 1, -6) and root((1, -5, 0), 0) and root((1, -5, 0), 5)

b = Board('Board 1 - Straight Lines and Quadratic Equations (Direct Teaching)',
          ['Overview', 'From fares to y = mx + c', 'Midpoints, special lines, brackets', 'Factorising & quadratics', 'Cup Stack Lab, Task & review'])

def steps(*rows): return '<div class="steps">' + ''.join(S(a, t) for a, t in rows) + '</div>\n'
def q(t, step=False): return '<div class="question%s">%s</div>\n' % (' step' if step else '', t)
def fin(t): return '<span class="final">%s</span>' % t
def clock(m): return '<div class="slide-timer" data-min="%d">%02d:00</div>' % (m, m)
def book(m, k, mins, tips, ext='Extended (after Core)', title='Textbook Practice'):
    b.slide(m, 'youdo', title, Board.youdo('Textbook', mins, ['🟢 <strong>Core:</strong> ' + EX[k][0], '🔵 <strong>%s:</strong> ' % ext + EX[k][1]] + tips), 'Questions &amp; Help', mins)
def qed(m, mins, notes):
    b.slide(m, 'rev', 'QED Pack Q%d' % m, r"""<div class="rule purple"><h3><span class="badge bg-exit">QED</span> Check · %d min</h3><ul class="checklist"><li>Open <strong>Kit → Lesson Plan → Chapter 10 Guide → Meeting %d → QED Pack Q%d</strong>.</li><li>Work on your own.</li>%s</ul></div>%s""" % (mins, m, m, ''.join('<li>%s</li>' % n for n in notes), clock(mins)), 'Common Mistakes', mins)
def kit(m, title, mins, hook, items, write):
    b.slide(m, 'wedo', title, r"""<div class="content-box"><h3><span class="badge bg-hook">Hook</span> %s</h3>%s</div>
<div class="rule"><ul class="checklist">%s</ul></div>
%s""" % (hook[0], hook[1], ''.join('<li>%s</li>' % i for i in items), clock(mins)), write, mins)

# ---------- diagrams ----------
def graph(xr, yr, body, w=290, h=None, sx=1, sy=1, tx=1, ty=1, names=('x', 'y')):
    """Grid with axes. xr/yr = (min, max); sx/sy = px per unit; tx/ty = label every ...; body(X, Y) returns SVG."""
    L, T = 26, 16; W, H = L + (xr[1] - xr[0]) * sx + 22, T + (yr[1] - yr[0]) * sy + 24
    X = lambda v: L + (v - xr[0]) * sx; Y = lambda v: T + (yr[1] - v) * sy
    ax, ay = X(max(0, xr[0])), Y(max(0, yr[0]))
    g = ''.join('<path d="M%g,%g V%g"/>' % (X(v), Y(yr[0]), Y(yr[1])) for v in range(xr[0], xr[1] + 1, tx))
    g += ''.join('<path d="M%g,%g H%g"/>' % (X(xr[0]), Y(v), X(xr[1])) for v in range(yr[0], yr[1] + 1, ty))
    t = ''.join('<text x="%g" y="%g" text-anchor="middle">%s</text>' % (X(v), ay + 14, str(v).replace('-', '−')) for v in range(xr[0], xr[1] + 1, tx) if v)
    t += ''.join('<text x="%g" y="%g" text-anchor="end">%s</text>' % (ax - 5, Y(v) + 4, str(v).replace('-', '−')) for v in range(yr[0], yr[1] + 1, ty) if v)
    t += '<text x="%g" y="%g" text-anchor="end">0</text>' % (ax - 5, ay + 14)
    s = '<svg viewBox="0 0 %g %g" style="width: %dpx; height: %dpx; flex-shrink: 0;"><rect width="%g" height="%g" fill="#fff"/><g stroke="#e2e8f0">%s</g>' % (W, H, w, round(w * H / W), W, H, g)
    s += '<g stroke="#2d3748" stroke-width="1.8"><path d="M%g,%g H%g"/><path d="M%g,%g V%g"/></g><g font-size="11" fill="#4a5568">%s</g>' % (X(xr[0]), ay, X(xr[1]) + 8, ax, Y(yr[0]), Y(yr[1]) - 8, t)
    s += '<g font-size="15" font-style="italic" font-family="serif" fill="#1a202c"><text x="%g" y="%g">%s</text><text x="%g" y="%g">%s</text></g>' % (X(xr[1]) + 10, ay + 4, names[0], ax + 6, Y(yr[1]) - 4, names[1])
    return s + body(X, Y) + '</svg>'
def seg(X, Y, p, r, c='#2b6cb0', w=2.8, dash='', cls=''):
    return '<path %sd="M%g,%g L%g,%g" stroke="%s" stroke-width="%g" fill="none"%s/>' % ('class="%s" ' % cls if cls else '', X(p[0]), Y(p[1]), X(r[0]), Y(r[1]), c, w, ' stroke-dasharray="%s"' % dash if dash else '')
def dot(X, Y, p, lab='', dx=7, dy=-7, c='#1a365d', anchor='start'):
    return '<circle cx="%g" cy="%g" r="4.5" fill="%s"/>' % (X(p[0]), Y(p[1]), c) + ('<text x="%g" y="%g" font-size="13" font-weight="bold" fill="%s" text-anchor="%s">%s</text>' % (X(p[0]) + dx, Y(p[1]) + dy, c, anchor, lab) if lab else '')
def lab(x, y, t, c, anchor='middle'): return '<text x="%g" y="%g" font-size="13" font-weight="bold" fill="%s" text-anchor="%s">%s</text>' % (x, y, c, anchor, t)
def step(s): return '<g class="step">%s</g>' % s
OR, GR = '#c05621', '#276749'
ROW = '<div style="display: flex; gap: 16px; align-items: center;">%s<div style="flex: 1;">%s</div></div>\n'

def g_appA(X, Y):
    return (seg(X, Y, (0, 8), (6, 23)) + ''.join(dot(X, Y, p) for p in ((2, 13), (4, 18), (6, 23)))
            + step(seg(X, Y, (2, 13), (4, 13), OR, 2.4, '5 3') + seg(X, Y, (4, 13), (4, 18), OR, 2.4, '5 3') + lab(X(3), Y(13) + 15, '2', OR) + lab(X(4) + 7, Y(15.5) + 4, '5', OR, 'start'))
            + step(dot(X, Y, (0, 8), '8', 8, 14, GR)))
def g_ex1(X, Y):
    return seg(X, Y, (-1, -3.5), (4, 4)) + dot(X, Y, (0, -2)) + dot(X, Y, (2, 1)) + step(seg(X, Y, (0, -2), (2, -2), OR, 2.4, '5 3') + seg(X, Y, (2, -2), (2, 1), OR, 2.4, '5 3') + lab(X(1), Y(-2) + 15, '2', OR) + lab(X(2) + 7, Y(-.5) + 4, '3', OR, 'start'))
def g_down(X, Y):
    return seg(X, Y, (-.5, 6), (3, -1)) + dot(X, Y, (0, 5)) + dot(X, Y, (2, 1)) + step(seg(X, Y, (0, 5), (2, 5), OR, 2.4, '5 3') + seg(X, Y, (2, 5), (2, 1), OR, 2.4, '5 3') + lab(X(1), Y(5) - 5, '2', OR) + lab(X(2) + 6, Y(3) + 4, '−4', OR, 'start'))
def g_mid(X, Y):
    return seg(X, Y, (-2, 1), (6, 5)) + dot(X, Y, (-2, 1), 'A(−2, 1)', -8, 18) + dot(X, Y, (6, 5), 'B(6, 5)', 4, -9, anchor='end') + step(dot(X, Y, (2, 3), 'M(2, 3)', 6, 18, OR))
def g_bis(X, Y):
    return (seg(X, Y, (0, 1), (4, 9)) + dot(X, Y, (0, 1), 'A', 8, 5) + dot(X, Y, (4, 9), 'B', 8, 4) + step(dot(X, Y, (2, 5), 'M', -9, -8, OR, 'end'))
            + step(seg(X, Y, (0, 6), (8, 2), OR) + '<path d="M%g,%g L%g,%g L%g,%g" fill="none" stroke="#1a365d" stroke-width="1.6"/>' % (X(2.27), Y(5.54), X(2.81), Y(5.27), X(2.54), Y(4.73))))
def g_int(X, Y):
    return seg(X, Y, (-.3, -12.9), (5, 3)) + step(dot(X, Y, (0, -12), '(0, −12)', 9, 5, OR)) + step(dot(X, Y, (4, 0), '(4, 0)', -8, -8, GR, 'end'))

def area(top, side, cells, w=300):
    """2 by 2 area model; the four cells are revealed one by one."""
    s = '<svg viewBox="0 0 310 200" style="width: %dpx; height: %dpx; flex-shrink: 0;"><rect width="310" height="200" fill="#fff"/>' % (w, w * 200 // 310)
    for x, t, wd in ((50, top[0], 150), (200, top[1], 100)): s += lab(x + wd / 2, 22, t, '#1a365d').replace('"13"', '"18"')
    for y, t, ht in ((32, side[0], 95), (127, side[1], 65)): s += lab(26, y + ht / 2 + 6, t, '#1a365d').replace('"13"', '"18"')
    for (x, y, wd, ht), t, c in zip(((50, 32, 150, 95), (200, 32, 100, 95), (50, 127, 150, 65), (200, 127, 100, 65)), cells, ('#bee3f8', '#c6f6d5', '#c6f6d5', '#fefcbf')):
        s += '<rect x="%d" y="%d" width="%d" height="%d" fill="%s" stroke="#2d3748" stroke-width="2"/>' % (x, y, wd, ht, c) + step(lab(x + wd / 2, y + ht / 2 + 7, t, '#1a202c').replace('"13"', '"20"'))
    return s + '</svg>'

# ---------- overview ----------
b.title('Straight Lines &amp; Quadratic Equations', 'Grade 9 Mathematics — Topic 10 · Board 1: Direct Teaching')
b.raw(0, '🗺️ Chapter Roadmap &amp; Success Criteria', r"""<table class="tbl">
<tr><th>Meeting</th><th>Topic</th><th>Key idea</th></tr>
<tr><td>1 (10.1)</td><td>Gradient and equation of a line</td><td>$y = mx + c$</td></tr>
<tr><td>2 (10.1–10.2)</td><td>Midpoints, special lines · Expanding brackets</td><td>mean of the coordinates · 🔵 $m_1 \times m_2 = -1$</td></tr>
<tr><td>3 (10.2)</td><td>Intercepts · 🔵 Factorising and solving</td><td>$x = 0$ or $y = 0$ · 🔵 $(x + p)(x + q) = 0$</td></tr>
<tr><td>4</td><td>Cup Stack Lab · <strong>Task</strong> · review</td><td>show what you can do</td></tr></table>
<div class="content-box mini"><h3><span class="badge bg-exit">WILT</span> I can…</h3><p>① find a gradient and write $y = mx + c$ ② find midpoints and parallel lines (🔵 perpendicular lines) ③ expand two brackets ④ find where a line crosses the axes ⑤ 🔵 factorise and solve quadratic equations.</p></div>
<div class="tip">📅 No chapter test: Chapters 9 and 10 are in <strong>EASE, 25–29 January</strong>.</div>""")

# ================= MEETING 1 =================
kit(1, 'Fare Finder', 15, ('🛵 Which app for 10 km?', r"""<p>Three online ojek apps. You only have old receipts.</p><table class="tbl"><tr><th>Distance</th><th>App A</th><th>App B</th><th>App C</th></tr><tr><td>2 km</td><td>Rp13,000</td><td>Rp10,000</td><td>Rp10,000</td></tr><tr><td>4 km</td><td>Rp18,000</td><td>Rp15,000</td><td>Rp18,000</td></tr><tr><td>6 km</td><td>Rp23,000</td><td>Rp20,000</td><td>Rp26,000</td></tr></table>"""), [
    r"""<strong>Alone, in your book (3 min):</strong> App A for 10 km? The distance doubles: does the fare double?""",
    r"""<strong>In pairs (6 min):</strong> open <strong>Kit → Interactive Media 1</strong>. Which part stays the same? Which part changes?"""], 'Our Predictions')
b.slide(1, 'lec', 'From the Graph to an Equation', ROW % (graph((0, 6), (0, 24), g_appA, 255, sx=36, sy=10, ty=4), r"""<div class="content-box"><p><strong>App A:</strong> $y$ thousand rupiah for $x$ km.</p></div>
<div class="rule step"><h3>Gradient $m$</h3><p>$\dfrac{\text{change in } y}{\text{change in } x} = \dfrac{18 - 13}{4 - 2} = $ <span class="final">$2.5$</span></p><p>Rp2,500 for each km</p></div>""")
    + r"""<div class="rule purple step"><h3>$y$-intercept $c$</h3><p>The value of $y$ when $x = 0$: &nbsp; $13 - 2 \times 2.5 = $ <span class="final">$8$</span> → the base fare is Rp8,000</p></div>
<div class="rule green step"><h3>Equation: &nbsp; $y = mx + c$ → $y = 2.5x + 8$</h3></div>""", 'Notes')
b.slide(1, 'lec', 'Read a Line from Its Equation', r"""<div class="rule"><h3>$y = mx + c$</h3><p>$m$ = gradient (how steep) &nbsp;·&nbsp; $c$ = where the line crosses the $y$-axis</p></div>
<div class="rule purple step"><h3>Parallel lines have equal gradients</h3><p>App A: $y = 2.5x + 8$ &nbsp;·&nbsp; App B: $y = 2.5x + 5$</p></div>
<div class="rule orange step"><h3>Vertical lines: $x = k$</h3><p>$x = 3$ passes through $(3, 0)$, $(3, 1)$, $(3, 2)$.</p></div>
<div class="content-box step"><p>🤔 In $y = 4x + 2$, which number is the price per km? Why? <span class="step"><strong>4</strong>: it multiplies $x$, the number of km.</span></p></div>
<div class="warn step">⚠️ $y = 6 - 2x$: the gradient is $-2$, not 6. Look for the number that multiplies $x$.</div>""", 'Notes')
b.slide(1, 'ido', 'Example 1 · Equation from a Grid 🟢', '<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 6px 18px;">\n<div>' + q(r"""(a) Find the equation.""") + graph((-1, 4), (-4, 4), g_ex1, 215, sx=32, sy=25) + '</div>\n<div>' + q(r"""(b) Find the equation.""") + graph((-1, 4), (-1, 7), g_down, 215, sx=32, sy=25) + '</div>\n<div>' + steps(
    ('Gradient', r"""$m = \frac{3}{2}$"""), ('Crosses', r"""$c = -2$"""), ('Answer', fin(r"""$y = \frac{3}{2}x - 2$"""))) + '</div>\n<div>' + steps(
    ('Gradient', r"""$m = \frac{-4}{2} = -2$"""), ('Crosses', r"""$c = 5$"""), ('Answer', fin(r"""$y = -2x + 5$"""))) + '</div></div>\n')
b.slide(1, 'ido', 'Example 2 · Parallel, Vertical, Two Points', q(r"""🟢 Write the equation of the line parallel to $y = 3x + 7$ through $(0, -5)$.""") + steps(
    ('Parallel', r"""same gradient, $m = 3$; &nbsp; $(0, -5)$ gives $c = -5$ → """ + fin('$y = 3x - 5$'))) + q(r"""🟢 Write the equation of the vertical line through $(-2, 5)$.""", True) + steps(
    ('Vertical', r"""$x$ is always $-2$ → """ + fin('$x = -2$'))) + q(r"""🔵 Find the equation of the line through $(2, 1)$ and $(5, 10)$.""", True) + steps(
    ('Gradient', r"""$m = \frac{10 - 1}{5 - 2} = \frac93 = 3$"""),
    ('Find c', r"""put $(2, 1)$ in $y = 3x + c$: &nbsp; $1 = 6 + c \Rightarrow c = -5$"""),
    ('Answer', fin('$y = 3x - 5$')),
    ('Check', r"""$x = 5$: $3 \times 5 - 5 = 10$ ✔""")))
b.slide(1, 'wedo', 'Mini-Whiteboards', r"""<div class="content-box"><p>✍️ Boards up on <strong>3 – 2 – 1</strong>!</p></div>
""" + q(r"""(a) 🟢 $y = 7 - 3x$ &nbsp; Gradient? $y$-intercept?""") + steps(('(a)', fin('$m = -3$') + ' &nbsp; ' + fin('$c = 7$')))
    + q(r"""(b) 🟢 Parallel to $y = -2x + 9$, through $(0, -1)$. Equation?""") + steps(('(b)', fin('$y = -2x - 1$')))
    + q(r"""(c) 🟢 Vertical line through $(4, 9)$. Equation?""") + steps(('(c)', fin('$x = 4$')))
    + q(r"""(d) 🔵 Line through $(-1, 8)$ and $(3, 0)$. Equation?""") + steps(('(d)', r"""$m = \frac{0 - 8}{3 - (-1)} = -2$, &nbsp; $c = 6$ → """ + fin('$y = -2x + 6$'))), 'Common Mistakes')
book(1, '1', 30, [r"""Paired relay: A does one part, B checks and says <strong>why</strong>. Then swap.""", r"""Both write every answer in their own book.""", r"""First two parts right? Move to the next question."""])
qed(1, 10, ['Draw the "rise and run" triangle before you calculate.'])
b.slide(1, 'rev', 'Exit Ticket', q(r"""A taxi costs Rp14,000 for 3 km and Rp20,000 for 5 km. The price per km is always the same.""") + r"""<div class="rule purple"><h3><span class="badge bg-exit">Exit ticket</span> In your exercise book · 5 min</h3><p>(a) Write an equation for the fare, $y$ thousand rupiah, for $x$ km.</p><p>(b) Explain what each number in your equation means.</p></div>
""" + clock(5), 'Notices', 5)

# ================= MEETING 2 =================
kit(2, 'Campus Map', 10, ('🗺️ Where is halfway?', r"""<p>The school wants one water station <strong>exactly halfway</strong> between the Dorm and the Canteen. Where should it go?</p>"""), [
    r"""Point to a place first. Then find the coordinates: <strong>Kit → Interactive Media 2</strong>.""",
    r"""Which two paths are parallel? How can you be sure without measuring angles?""",
    r"""🔵 Two paths cross at a right angle. Multiply their gradients. What do you notice?"""], 'Our Guesses')
b.slide(2, 'lec', 'Midpoints and Parallel Lines 🟢', r"""<div class="rule"><h3>Midpoint = the mean of the coordinates</h3><p style="text-align: center;">$\left( \dfrac{x_1 + x_2}{2}, \; \dfrac{y_1 + y_2}{2} \right)$</p></div>
<div class="content-box step"><p>🤔 Why do we <strong>add</strong> the two $x$-coordinates, and not subtract them?</p></div>
<div class="steps">""" + S('Answer', r"""Halfway is the mean: add, then divide by 2. Subtracting gives the distance between them.""") + r"""</div>
<div class="rule purple step"><h3>Parallel line through a point on the $y$-axis</h3><p>① Copy the gradient $m$. &nbsp; ② The point $(0, c)$ gives $c$.</p></div>
<div class="warn step">⚠️ $y = 3x + 1$ and $y = -3x + 1$ are <strong>not</strong> parallel: the signs are different.</div>""", 'Notes')
b.slide(2, 'lec', 'Rearranging and Right Angles 🔵', r"""<div class="rule"><h3>$ax + by = c$ → make $y$ the subject</h3><p>$2x + 5y = 20 \;\Rightarrow\; 5y = -2x + 20 \;\Rightarrow\; y = -\frac25 x + 4$</p></div>
<div class="rule purple step"><h3>Perpendicular lines: $m_1 \times m_2 = -1$</h3><p>Turn the fraction over and change the sign: &nbsp; $\frac23 \to -\frac32$, &nbsp; $-4 \to \frac14$</p></div>
<div class="rule orange step"><h3>Perpendicular bisector of $AB$</h3><p>The line through the <strong>midpoint</strong> of $AB$, at a <strong>right angle</strong> to $AB$.</p></div>
<div class="warn step">⚠️ In $2x + 5y = 20$ the gradient is <strong>not</strong> 2. Rearrange first.</div>""", 'Notes')
b.slide(2, 'ido', 'Example 1 · Midpoint 🟢', q(r"""$A$ is $(-2, 1)$ and $B$ is $(6, 5)$. Find the midpoint $M$ of $AB$.""") + steps(
    ('x', r"""$\frac{-2 + 6}{2} = \frac42 = 2$"""),
    ('y', r"""$\frac{1 + 5}{2} = \frac62 = 3$"""),
    ('Answer', fin('$M(2, 3)$'))) + '<div style="text-align: center;">' + graph((-3, 7), (0, 6), g_mid, 370, sx=30, sy=27) + '</div>\n')
b.slide(2, 'ido', 'Example 2 · Gradient of 3x + 4y = 24 🔵', q(r"""(a) Find the gradient of $3x + 4y = 24$.""") + steps(
    ('Move 3x', r"""$4y = -3x + 24$"""),
    ('Divide by 4', r"""$y = -\frac34 x + 6$"""),
    ('Answer', fin(r"""$m = -\frac34$"""))) + q(r"""(b) Find the equation of the perpendicular line through $(0, 1)$.""", True) + steps(
    ('Turn over', r"""$-\frac34 \to \frac43$"""),
    ('Check', r"""$-\frac34 \times \frac43 = -1$ ✔"""),
    ('Answer', fin(r"""$y = \frac43 x + 1$"""))))
b.slide(2, 'ido', 'Example 3 · Perpendicular Bisector 🔵', q(r"""$A$ is $(0, 1)$ and $B$ is $(4, 9)$. Find the equation of the perpendicular bisector of $AB$.""") + ROW % (
    graph((0, 8), (0, 10), g_bis, 260, sx=26, sy=26), steps(
    ('Midpoint', r"""$M = (2, 5)$"""),
    ('Gradient', r"""of $AB$: $\frac{9 - 1}{4 - 0} = 2$"""),
    ('Turn over', r"""$2 \to -\frac12$"""),
    ('Find c', r"""put $(2, 5)$ in $y = -\frac12 x + c$: $5 = -1 + c$, so $c = 6$"""),
    ('Answer', fin(r"""$y = -\frac12 x + 6$""")))))
b.slide(2, 'wedo', 'Spot the Mistake (5 min)', r"""<div class="content-box"><p>🔎 Each line has <strong>one</strong> mistake. Find it and correct it. Boards up on <strong>3 – 2 – 1</strong>!</p></div>
""" + q(r"""(a) 🟢 The midpoint of $(3, 6)$ and $(9, 12)$ is $(3, 3)$.""") + steps(('(a)', r"""They subtracted. Add, then halve: $\left(\frac{3 + 9}{2}, \frac{6 + 12}{2}\right) = $ """ + fin('$(6, 9)$')))
    + q(r"""(b) 🟢 $y = -2x + 1$ is parallel to $y = 2x - 3$.""") + steps(('(b)', r"""$-2 \ne 2$ → """ + fin('not parallel') + r""" &nbsp; A parallel line has the form $y = 2x + c$."""))
    + q(r"""(c) 🔵 A line has gradient 4, so the perpendicular gradient is $-4$.""") + steps(('(c)', r"""$4 \times (-4) = -16$, not $-1$ → """ + fin(r"""$-\frac14$"""))), 'Corrections')
book(2, '2a', 20, [r"""Ex 10.7: find the <strong>midpoint only</strong>. Skip every "find the length" part (Chapter 11)."""], title='Textbook Practice · Part 1')
b.slide(2, 'lec', 'Part 2 · The Area Model', r"""<div class="content-box"><p>A rectangle is $x + 5$ long and $x + 3$ wide. What is its area?</p></div>
""" + ROW % (area(('x', '+5'), ('x', '+3'), ('x²', '5x', '3x', '15')), r"""<div class="rule step"><h3>Add the four parts</h3><p>$x^2 + 5x + 3x + 15$</p><p>= <span class="final">$x^2 + 8x + 15$</span></p></div>""")
    + r"""<div class="rule purple step"><h3>Two brackets → four multiplications</h3><p>Multiply every term in the first bracket by every term in the second. Then collect the $x$ terms.</p></div>
<div class="warn step">⚠️ $(x + 5)^2$ means $(x + 5)(x + 5) = x^2 + 10x + 25$. It is <strong>not</strong> $x^2 + 25$.</div>""", 'Notes')
b.slide(2, 'ido', 'Example 4 · Negative Numbers', q(r"""🟢 Expand and simplify $(x - 7)(x + 6)$.""") + ROW % (area(('x', '+6'), ('x', '−7'), ('x²', '6x', '−7x', '−42'), 245), steps(
    ('Add', r"""$x^2 + 6x - 7x - 42$"""),
    ('Answer', fin(r"""$x^2 - x - 42$""")))) + q(r"""🟢 $(x + 2)(x - 9)$""", True) + steps(
    ('Expand', r"""$x^2 - 9x + 2x - 18 = $ """ + fin(r"""$x^2 - 7x - 18$"""))) + q(r"""🔵 $(3x - 2)(x + 5)$""", True) + steps(
    ('Expand', r"""$3x^2 + 15x - 2x - 10 = $ """ + fin(r"""$3x^2 + 13x - 10$"""))))
b.slide(2, 'wedo', 'Spot the Mistake + Mini-Whiteboards (3 min)', q(r"""🔎 Find the mistake: $(x + 6)(x + 4) = x^2 + 24$""") + steps(('Correct', r"""The $x$ terms $4x + 6x$ are missing → """ + fin(r"""$x^2 + 10x + 24$""")))
    + q(r"""(a) 🟢 $(x + 7)(x + 2)$""") + steps(('(a)', fin(r"""$x^2 + 9x + 14$""")))
    + q(r"""(b) 🟢 $(x - 4)(x - 5)$""") + steps(('(b)', fin(r"""$x^2 - 9x + 20$""") + r""" &nbsp; (negative × negative = positive)"""))
    + q(r"""(c) 🔵 $(x - 8)^2$""") + steps(('(c)', fin(r"""$x^2 - 16x + 64$"""))), 'Common Mistakes')
book(2, '2b', 12, [r"""Draw the 2 by 2 grid when you are not sure."""], title='Textbook Practice · Part 2')
qed(2, 10, [r"""Check: did you write all four multiplications?"""])

# ================= MEETING 3 =================
kit(3, 'Tile Floor', 15, ('🏠 A tegel kunci floor', r"""<p>In an old Semarang house you have <strong>1 large square tile, 5 long tiles and 6 small tiles</strong>. Can you make one full rectangle with no gaps?</p>"""), [
    r"""In pairs, open <strong>Kit → Interactive Media 3</strong>.""",
    r"""Arrange $x^2 + 5x + 6$, then $x^2 + 7x + 12$, then $x^2 + 6x + 9$.""",
    r"""Write the side lengths each time. How are the two numbers connected to 5 and 6?"""], 'Side Lengths')
b.slide(3, 'lec', 'Where Does a Line Cross the Axes? 🟢', q(r"""Where does $y = 3x - 12$ cross the axes?""") + ROW % (graph((-1, 6), (-14, 4), g_int, 250, sx=30, sy=15, ty=2), r"""<div class="rule"><h3>Two short rules</h3><p>On the $y$-axis, $x = 0$.</p><p>On the $x$-axis, $y = 0$.</p></div>
""" + steps(('x = 0', r"""$y = 3 \times 0 - 12$ → """ + fin('$(0, -12)$')), ('y = 0', r"""$3x - 12 = 0$, $3x = 12$, $x = 4$ → """ + fin('$(4, 0)$'))))
    + r"""<div class="warn step">⚠️ Write a point as two coordinates: $(4, 0)$, not just 4.</div>""", 'Notes')
b.slide(3, 'lec', 'Factorise and Solve 🔵', r"""<div class="rule"><h3>Factorising is expanding in reverse</h3><p>$x^2 + bx + c = (x + p)(x + q)$ &nbsp; with &nbsp; $p + q = b$ &nbsp; and &nbsp; $pq = c$</p></div>
<div class="rule purple step"><h3>Difference of two squares</h3><p>$x^2 - a^2 = (x - a)(x + a)$</p></div>
<div class="rule orange step"><h3>Solve: make one side 0, then factorise</h3><p>If the product is 0, one factor is 0:</p><p>$(x - 2)(x - 7) = 0$ → $x = 2$ or $x = 7$</p></div>
<div class="content-box step"><p>🤔 Why must one side be zero before we factorise?</p></div>
<div class="steps">""" + S('Answer', r"""Only a product of 0 tells us a factor: one of them must be 0.""") + r"""</div>""", 'Notes')
b.slide(3, 'ido', 'Example 1 · Intercepts 🟢', q(r"""Where does $y = -2x + 8$ cross the axes?""") + steps(
    ('x = 0', r"""$y = 8$ → """ + fin('$(0, 8)$')),
    ('y = 0', r"""$-2x + 8 = 0 \Rightarrow 2x = 8 \Rightarrow x = 4$ → """ + fin('$(4, 0)$'))) + q(r"""Where does $y = \frac12 x - 3$ cross the axes?""", True) + steps(
    ('x = 0', r"""$y = -3$ → """ + fin('$(0, -3)$')),
    ('y = 0', r"""$\frac12 x = 3 \Rightarrow x = 6$ → """ + fin('$(6, 0)$'))) + r"""<div class="tip step">💡 To sketch the line, plot the two points and join them with a ruler.</div>""")
b.slide(3, 'ido', 'Example 2 · Factorise 🔵', q(r"""$x^2 + 9x + 20$""") + steps(
    ('Pairs of 20', r"""$1 \times 20$, &nbsp; $2 \times 10$, &nbsp; $4 \times 5$ → sum 9: 4 and 5"""),
    ('Answer', fin(r"""$(x + 4)(x + 5)$"""))) + q(r"""$x^2 - 2x - 15$""", True) + steps(
    ('Pairs of −15', r"""one is negative; the sum is $-2$: $-5$ and $3$"""),
    ('Answer', fin(r"""$(x - 5)(x + 3)$"""))) + q(r"""$x^2 - 81$""", True) + steps(
    ('Squares', r"""$x^2 - 9^2 = $ """ + fin(r"""$(x - 9)(x + 9)$"""))) + r"""<div class="tip step">💡 Always expand again to check.</div>""")
b.slide(3, 'ido', 'Example 3 · Solve 🔵', q(r"""Solve $x^2 - 9x + 14 = 0$""") + steps(
    ('Factorise', r"""$(x - 2)(x - 7) = 0$"""),
    ('Answer', fin('$x = 2$ or $x = 7$'))) + q(r"""Solve $x^2 + 3x = 10$""", True) + steps(
    ('Make 0', r"""$x^2 + 3x - 10 = 0$"""),
    ('Factorise', r"""$(x + 5)(x - 2) = 0$"""),
    ('Answer', fin('$x = -5$ or $x = 2$')),
    ('Check', r"""$(-5)^2 + 3(-5) = 10$ ✔ &nbsp; $2^2 + 3(2) = 10$ ✔""")) + r"""<div class="warn step">⚠️ The signs change: $(x + 5) = 0$ gives $x = -5$.</div>""")
b.slide(3, 'wedo', 'Spot the Mistake (8 min)', q(r"""(a) 🟢 $(x - 6)(x - 7) = x^2 - 13x - 42$""") + steps(('(a)', r"""$(-6) \times (-7) = +42$ → """ + fin(r"""$x^2 - 13x + 42$""")))
    + q(r"""(b) 🟢 $y = 2x - 4$ crosses the $x$-axis at $-4$.""") + steps(('(b)', r"""$-4$ is on the $y$-axis. Put $y = 0$: $2x = 4$ → """ + fin('$(2, 0)$')))
    + q(r"""(c) 🔵 $x^2 + x - 6 = (x - 3)(x + 2)$""") + steps(('(c)', r"""$-3 + 2 = -1$, but we need $+1$ → """ + fin(r"""$(x + 3)(x - 2)$""")))
    + q(r"""(d) 🔵 $x^2 - 5x = 0$, so $x = 5$ only.""") + steps(('(d)', r"""$x(x - 5) = 0$ → """ + fin('$x = 0$ or $x = 5$'))), 'Corrections', 8)
book(3, '3', 32, [r"""🟢 Show $x = 0$ and $y = 0$ as two separate steps.""", r"""🔵 List all the factor pairs of the last number first."""], 'Extended (start here)')
qed(3, 15, [r"""Expand your answer to check it."""])

# ================= MEETING 4 =================
b.slide(4, 'wedo', 'Cup Stack Lab · Understand and Predict', r"""<div class="content-box"><h3><span class="badge bg-hook">Hook</span> 🥤 How tall is a stack of 20 cups?</h3><p>You have only 8 cups and 1 ruler. Work in your group and write in your own exercise book.</p></div>
<div class="rule"><h3>Understand (5 min)</h3><ul class="checklist"><li>Which parts make up the height of the stack?</li><li>What can we ignore?</li></ul></div>
<div class="rule purple"><h3>Predict (2 min)</h3><ul class="checklist"><li>On your own: write your first prediction for 20 cups.</li></ul></div>
""" + clock(7), 'Our Predictions', 7)
b.slide(4, 'wedo', 'Cup Stack Lab · Formulate and Calculate', r"""<div class="rule"><h3>Formulate (10 min)</h3><ul class="checklist"><li>Measure stacks of 2, 4, 6 and 8 cups.</li><li>Make a table and a graph.</li><li>Write a rule for the height $h$ cm of $n$ cups.</li></ul></div>
<table class="tbl"><tr><th>Cups, $n$</th><td>2</td><td>4</td><td>6</td><td>8</td></tr><tr><th>Height, $h$ cm</th><td>&nbsp;</td><td>&nbsp;</td><td>&nbsp;</td><td>&nbsp;</td></tr></table>
<div class="rule purple"><h3>Calculate (3 min)</h3><ul class="checklist"><li>Use your rule to find the height of 20 cups.</li></ul></div>
<div class="tip step">💡 Stuck? What does each extra cup add?</div>
""" + clock(13), 'Class Results', 13)
b.slide(4, 'wedo', 'Cup Stack Lab · Interpret', r"""<div class="content-box"><p>📏 Build one stack of 20 cups together and measure it. How close was each group?</p></div>
<div class="rule"><h3>Interpret (10 min)</h3><ul class="checklist"><li>What does the gradient mean?</li><li>What does the other number mean?</li><li>When would the rule stop working?</li></ul></div>
""" + clock(10), 'Predicted and Measured', 10)
b.slide(4, 'youdo', 'Task (graded)', Board.youdo('Task', 25, [
    r"""Your teacher gives or shows you the questions: <strong>Straight Lines in Real Life</strong>.""",
    r"""Check your version: <strong>A</strong> or <strong>B</strong>. Write “Task, Version A” or “Task, Version B” at the top of a new page.""",
    r"""Work on your own. Copy the step labels and show all your working.""",
    r"""🟢 (a)–(f) first (8 marks), then 🔵 (g)–(h) (2 marks).""",
    r"""Stuck on (b) after 5 minutes? You may ask for the hint card. Write “H” next to the part."""]), 'Notices', 25)
b.slide(4, 'rev', 'Which Rule?', r"""<div class="content-box"><p>🎲 Cold call: say the first step only. Do not calculate.</p></div>
<table class="tbl"><tr><th>The question says…</th><th>First step</th></tr>
<tr><td>🟢 "parallel to $y = 5x + 1$"</td><td class="step">copy the gradient: $m = 5$</td></tr>
<tr><td>🟢 "the midpoint of $AB$"</td><td class="step">add the $x$-coordinates and halve; the same for $y$</td></tr>
<tr><td>🟢 "crosses the $x$-axis"</td><td class="step">put $y = 0$</td></tr>
<tr><td>🟢 "expand and simplify"</td><td class="step">four multiplications, then collect the $x$ terms</td></tr>
<tr><td>🔵 "the gradient of $ax + by = c$"</td><td class="step">make $y$ the subject</td></tr>
<tr><td>🔵 "perpendicular to…"</td><td class="step">turn the gradient over and change the sign</td></tr>
<tr><td>🔵 "solve $x^2 + bx = c$"</td><td class="step">make one side 0, then factorise</td></tr></table>""", 'Common Mistakes')
book(4, '4', 15, [r"""Mark with the back of the book. This practice is not graded."""], title='Exam Practice')
qed(4, 7, [r"""Not finished? Do the rest at home."""])
b.slide(4, 'rev', 'Reflection', r"""<div class="rule purple"><h3><span class="badge bg-exit">Reflect</span> In your exercise book · 3 min</h3><ul class="checklist"><li>Rate your interest in Chapter 10 from 1 to 5.</li><li>Which step was the hardest today: <strong>Understand, Formulate, Calculate</strong> or <strong>Interpret</strong>? Why?</li></ul></div>
<div class="tip">📚 Hand in your exercise book before you leave.</div>
<div class="content-box"><p>Optional practice for <strong>EASE (25–29 January)</strong>: the Practice Paper at the end of the lesson plan.</p></div>
""" + clock(3), 'Notices', 3)

# h3 is a flex box: keep words and maths of one heading together
b.slides = [re.sub(r'<h3>([^<]*\$[^<]*)</h3>', r'<h3><span>\1</span></h3>', s) for s in b.slides]
out = os.path.join(DIR, 'bd-01.html')
print('slides', b.build(out), '->', out)

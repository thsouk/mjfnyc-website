"""Generate public/assets/layout.css from measurements of the original Canva site.

Usage: python3 tools/gen_layout.py tools/canva-measurements.json > public/assets/layout.css

The measurements file holds, for each viewport width, the box (top/left/width/height,
relative to its section) and rendered font size of every block on the Canva page.
Canva lays the page out three ways:
  * width >= 1366: a fixed 1366 px canvas, centred;
  * 1025-1365:     the same canvas scaled by width/1366;
  * <= 1024:       its responsive mode, where text shrinks on a curve and gaps compress.
This script reproduces the first two exactly (canvas units) and the third by linear
interpolation between the measured widths.
"""
import json
import sys

RESPONSIVE = [360, 375, 390, 414, 430, 450, 480, 540, 600, 700, 768, 820, 900, 1024]
DESKTOP = 1366

data = json.load(open(sys.argv[1]))
geo = {int(w): v for w, v in data.items()}


def find(w, sec, key):
    for e in geo[w]:
        if e['s'] != sec:
            continue
        if key == 'IMG:thin-line':  # the "Team" underline; its file name changes on every load
            if e['k'].startswith('IMG:') and e['h'] < 8:
                return e
        elif e['k'].startswith(key):
            return e
    raise KeyError(f'{w} s{sec} {key}')


def sec_h(w, sec):
    return find(w, sec, 'SECTION')['h']


# Font-size correction: how much wider the original font runs than our stand-in.
F_TITLE, F_LINK, F_CUR, F_KICK, F_BTN, F_TEAM = 1.051, 1.055, 1.075, 1.052, 1.094, 0.967
F_HEAVY = {'Intro': 1.054, 'Call for Artists': 1.076, 'Past Artists': 1.077,
           'Support the return of': 1.058, 'The 6th Edition': 1.061}
BODY_R = 1.375  # line pitch / font size for 16 px Libre Baskerville (22 px)

# (selector, section, canva key, kind, options). Order = vertical flow order.
BLOCKS = {
    1: [('.b-logo', 'IMG:b71a15d5.png', 'img', {}),
        ('.b-title', 'T:Mediterranean Jazz Festival', 'text', {'f': F_TITLE, 'r': 1.397}),
        ('.b-tagline', 'T:Jazz, improvisation', 'text', {'f': 1, 'r': BODY_R, 'minfs': 12}),
        ('.b-kicker', 'T:6TH EDITION', 'text', {'f': F_KICK, 'r': 1.38}),
        ('.b-lede', 'T:Returning', 'text', {'f': 1, 'r': BODY_R}),
        ('.b-links', 'T:Support the Festival', 'links', {'f': F_LINK})],
    2: [('.b-s2-h1', 'T:Intro', 'text', {'f': F_HEAVY['Intro'], 'r': 1.38}),
        ('.b-s2-p1', 'T:Founded', 'text', {'f': 1, 'r': BODY_R}),
        ('.b-s2-h2', 'T:A festival', 'text', {'f': 1, 'r': 1.38}),
        ('.b-s2-p2', 'T:The Mediterranean has', 'text', {'f': 1, 'r': BODY_R})],
    3: [('.b-s3-h', 'T:Call for Artists', 'text', {'f': F_HEAVY['Call for Artists'], 'r': 1.38}),
        ('.b-s3-body', 'T:Applications', 'text', {'f': 1, 'r': BODY_R}),
        ('.b-s3-btn', 'A:Apply Now', 'button', {'label': 'T:Apply Now'}),
        ('.b-s3-guide', 'T:Artist or ensemble', 'text', {'f': 1, 'r': BODY_R})],
    4: [('.b-s4-h', 'T:The 6th Edition', 'text', {'f': F_HEAVY['The 6th Edition'], 'r': 1.38}),
        ('.b-s4-sub', 'T:- New York City', 'text', {'f': 1, 'r': 1.397}),
        ('.b-s4-body', 'T:After a pause', 'text', {'f': 1, 'r': BODY_R}),
        ('.b-s4-btn', 'A:Become a Partner', 'button', {'label': 'T:Become a Partner'})],
    5: [('.b-s5-cur', 'T:Curatorial', 'left-text', {'f': F_CUR, 'r': 1.059}),
        ('.b-s5-team', 'T:Team', 'left-text', {'f': F_TEAM, 'r': 1.049}),
        ('.b-s5-ul', 'IMG:thin-line', 'left-box', {}),
        ('.b-s5-f1', 'IMG:ed932f1e.jpg', 'frame', {}),
        ('.b-s5-n1', 'T:Andreas Arnold', 'name', {}),
        ('.b-s5-f2', 'IMG:a7f6acad.jpg', 'frame', {}),
        ('.b-s5-n2', 'T:Layale Chaker', 'name', {}),
        ('.b-s5-f3', 'IMG:571b88d3.jpg', 'frame', {}),
        ('.b-s5-n3', 'T:Petros Klampanis', 'name', {})],
    6: [('.b-s6-h1', 'T:Five editions', 'text', {'f': 1, 'r': 1.38}),
        ('.b-s6-p1', 'T:Since its debut', 'text', {'f': 1, 'r': BODY_R}),
        ('.b-s6-h2', 'T:Past Artists', 'text', {'f': F_HEAVY['Past Artists'], 'r': 1.38}),
        ('.b-s6-p2', 'T:Past editions have', 'text', {'f': 1, 'r': BODY_R})],
    7: [('.b-s7-k', 'T:Support the return of', 'text', {'f': F_HEAVY['Support the return of'], 'r': 1.38}),
        ('.b-s7-n', 'T:MJF NYC', 'text', {'f': 1, 'r': 1.392}),
        ('.b-s7-body', 'T:Mediterranean Jazz Festival NY', 'text', {'f': 1, 'r': BODY_R})],
    8: [('.b-s8-h', 'T:Get in touch', 'text', {'f': 1, 'r': 1.38}),
        ('.b-s8-body', 'T:For partnerships', 'text', {'f': 1, 'r': BODY_R}),
        ('.b-s8-logo', 'IMG:b71a15d5.png', 'img', {})],
}
MIN_FONT = {}  # e.g. {'.b-tagline': 12} to keep the tagline readable; Canva shrinks it to ~8 px on phones
SECTION_SEL = {1: '.s1', 2: '.s2', 3: '.s3', 4: '.s4', 5: '.s5', 6: '.s6', 7: '.s7', 8: '.s8'}


def values(w):
    """Return {selector: {prop: value_px or ('raw', str)}} for one viewport width."""
    out = {}
    W = w
    for sec, blocks in BLOCKS.items():
        out[SECTION_SEL[sec]] = {'min-height': sec_h(w, sec)}
        prev_bottom = 0.0
        flow = blocks
        if w == DESKTOP and sec == 5:
            flow = blocks[:3]  # desktop team cards are a 3-column grid, handled below
        for sel, key, kind, o in flow:
            e = find(w, sec, key)
            p = {}
            top, h = e['top'], e['h']
            if kind == 'img':
                p.update({'margin-top': top - prev_bottom, 'width': e['w'], 'height': e['w']})
            elif kind == 'text':
                fs = e['fs']
                p.update({'margin-top': top - prev_bottom, 'font-size': fs * o['f']})
                if w == DESKTOP:
                    p['width'] = e['w']
                else:
                    # Canva wraps a text box at the narrower of 92% of the screen and its desktop
                    # width scaled by the current text size; shorter text keeps its desktop lines.
                    scale = find(w, 2, 'T:Founded')['fs'] / 16
                    p['max-width'] = min(0.92 * w, find(DESKTOP, sec, key)['w'] * scale * 1.02)  # 2% slack: Canva's boxes hug the text exactly
            elif kind == 'left-text':
                p.update({'margin-top': top - prev_bottom, 'font-size': e['fs'] * o['f'], 'margin-left': e['left']})
            elif kind == 'left-box':
                p.update({'margin-top': top - prev_bottom, 'margin-left': e['left'], 'width': e['w'], 'height': e['h']})
            elif kind == 'links':
                a1, a2 = find(w, sec, 'A:Support the Festival'), find(w, sec, 'A:Contact us')
                fs = e['h'] / BODY_R
                p.update({'margin-top': top - prev_bottom, 'height': h, 'font-size': fs * o['f'],
                          '--x1': a1['left'] + a1['w'] / 2 - W_center(w), '--x2': a2['left'] + a2['w'] / 2 - W_center(w)})
            elif kind == 'button':
                lab = find(w, sec, o['label'])
                p.update({'margin-top': top - prev_bottom, '--bw': e['w'], '--bh': e['h'], '--bfs': lab['fs'] * F_BTN})
            elif kind == 'frame':
                p.update({'margin-top': top - prev_bottom, 'width': e['w'], 'height': e['h']})
            elif kind == 'name':
                p.update({'margin-top': top - prev_bottom, 'font-size': e['fs'], 'width': e['w']})
            if kind in ('text', 'img', 'button', 'frame', 'name'):
                # Canva's boxes are not always centred on the page: keep the same offset
                p['left'] = e['left'] + e['w'] / 2 - W_center(w)
            prev_bottom = top + h
            out[sel] = p
        if w == DESKTOP and sec == 5:
            f1, f2 = find(w, 5, 'IMG:ed932f1e.jpg'), find(w, 5, 'IMG:a7f6acad.jpg')
            n1 = find(w, 5, 'T:Andreas Arnold')
            out['.team-grid'] = {'margin-top': f1['top'] - prev_bottom, 'margin-left': f1['left'],
                                 '--col': f1['w'], '--gap': f2['left'] - (f1['left'] + f1['w'])}
            out['.frame'] = {'height': f1['h']}
            out['.person__text'] = {'margin-top': n1['top'] - (f1['top'] + f1['h']), 'font-size': n1['fs']}
    return out


def W_center(w):
    return min(w, DESKTOP) / 2


def line_heights():
    """Line heights depend only on the font ratio, so they are constant."""
    lh = {}
    for sec, blocks in BLOCKS.items():
        for sel, key, kind, o in blocks:
            if kind in ('text', 'left-text'):
                lh[sel] = round(o['r'] / o['f'], 4)
            if kind == 'links':
                lh[sel] = round(BODY_R / o['f'], 4)
    return lh


def fmt(v):
    return f'{v:.3f}'.rstrip('0').rstrip('.')


def desktop_css():
    vals = values(DESKTOP)
    lines = ['/* >= 1025 px: the 1366 px desktop canvas, scaled by width/1366 below 1366 px */',
             '.page > * { --u: min(1px, 100cqw / 1366); }',
             '/* on the desktop canvas these sit on one line; on narrower layouts they wrap like the original */',
             '.b-kicker, .b-s2-h2, .b-s4-h, .b-s6-h1 { white-space: nowrap; }',
             '@container page (width <= 1024px) { .b-kicker, .b-s2-h2, .b-s4-h, .b-s6-h1 { white-space: normal; } }']
    for sel, props in vals.items():
        decl = []
        for k, v in props.items():
            expr = f'calc({fmt(v)} * var(--u))'
            if k == 'font-size' and sel in MIN_FONT:
                expr = f'max({MIN_FONT[sel]}px, {expr})'
            decl.append(f'{k}: {expr}')
        lines.append(f'{sel} {{ {"; ".join(decl)}; }}')
    return '\n'.join(lines)


def responsive_css():
    per_w = {w: values(w) for w in RESPONSIVE}
    text_sels = [sel for blocks in BLOCKS.values() for sel, key, kind, o in blocks if kind == 'text']
    out = ['/* <= 1024 px: Canva\'s responsive mode, interpolated between measured widths */',
           '@container page (width <= 1024px) {',
           f'  {", ".join(text_sels)} {{ width: fit-content; }}',
           '  .team-grid { display: block; margin: 0; }',
           '  .person__text { margin-top: 0; }',
           '}']
    for i in range(len(RESPONSIVE) - 1):
        a, b = RESPONSIVE[i], RESPONSIVE[i + 1]
        cond = f'(width <= {b}px)' if i == 0 else f'(width > {a}px) and (width <= {b}px)'
        out.append(f'@container page {cond} {{')
        va, vb = per_w[a], per_w[b]
        for sel in va:
            decl = []
            for k, x in va[sel].items():
                y = vb[sel].get(k)
                slope = (y - x) / (b - a)
                expr = f'{fmt(x)}px' if abs(slope) < 1e-4 else f'calc({fmt(x)}px + {fmt(slope)} * (100cqw - {a}px))'
                if k == 'font-size' and sel in MIN_FONT:
                    expr = f'max({MIN_FONT[sel]}px, {expr})'
                decl.append(f'{k}: {expr}')
            out.append(f'  {sel} {{ {"; ".join(decl)}; }}')
        out.append('}')
    return '\n'.join(out)


def static_css():
    lh = line_heights()
    rules = ['/* Line heights: constant ratios measured on the original */']
    for sel, v in lh.items():
        rules.append(f'{sel} {{ line-height: {v}; }}')
    rules += [
        '.b-tagline, .b-lede, .body { margin-left: auto; margin-right: auto; }',
        '.canvas > *, .frame, .person__text { position: relative; }',
        '.b-s3-guide { padding-bottom: 1lh; } /* the original ends this block with an empty line */',
        '.canvas > *, .b-s5-n1, .b-s5-n2, .b-s5-n3, .frame { max-width: 100%; }',
        '/* one-line headings: Canva sizes their boxes to the text, so never wrap them */',
        '.b-tagline, .b-s2-h1, .b-s3-h, .b-s4-sub, .b-s5-cur, .b-s5-team, .b-s6-h2, .b-s7-k, .b-s7-n, .b-s8-h { white-space: nowrap; }',
        '.b-s7-k, .b-s7-n { margin-left: auto; margin-right: auto; max-width: 100%; }',
        '.b-links .hero-link--support { --x: var(--x1); }',
        '.b-links .hero-link--contact { --x: var(--x2); }',
        '.b-s3-btn, .b-s4-btn { height: var(--bh); }',
        '.b-s3-btn .button, .b-s4-btn .button { width: var(--bw); height: var(--bh); font-size: var(--bfs); line-height: 1.257; }',
        '.team-grid { display: grid; grid-template-columns: repeat(3, var(--col)); column-gap: var(--gap); }',
        '.frame { width: 100%; margin-left: auto; margin-right: auto; }',
        '.person__text { margin-left: auto; margin-right: auto; }',
    ]
    return '\n'.join(rules)


print('/* GENERATED by tools/gen_layout.py from tools/canva-measurements.json. Edit those, not this file. */')
print(static_css())
print()
print(desktop_css())
print()
print(responsive_css())

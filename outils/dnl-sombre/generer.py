"""Génère la feuille sombre de la DNL à partir des feuilles existantes (règles à couleurs écrites en dur)."""
import re, colorsys, sys, json

def parse(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    out = []  # (media tuple, selector, [(prop, val)])
    i, n = 0, len(css)
    stack = []
    buf = ''
    while i < n:
        c = css[i]
        if c == '{':
            head = buf.strip(); buf = ''
            if head.startswith('@media') or head.startswith('@supports'):
                stack.append(head); i += 1; continue
            if head.startswith('@'):
                # skip block (keyframes, font-face, property)
                d = 1; i += 1
                while i < n and d:
                    if css[i] == '{': d += 1
                    elif css[i] == '}': d -= 1
                    i += 1
                continue
            j = css.index('}', i)
            body = css[i+1:j]
            decls = []
            for dcl in body.split(';'):
                if ':' in dcl:
                    p, v = dcl.split(':', 1)
                    decls.append((p.strip().lower(), v.strip()))
            out.append((tuple(stack), ' '.join(head.split()), decls))
            i = j + 1; continue
        if c == '}':
            if stack: stack.pop()
            buf = ''; i += 1; continue
        buf += c; i += 1
    return out

HEX = r'#[0-9a-fA-F]{3,8}\b'
RGBA = r'rgba?\(\s*[\d.]+\s*,\s*[\d.]+\s*,\s*[\d.]+\s*(?:,\s*[\d.]+\s*)?\)'
COL = re.compile('(' + HEX + '|' + RGBA + r'|\bwhite\b|\bblack\b)')

def to_rgba(t):
    t = t.strip()
    if t == 'white': return (255,255,255,1.0)
    if t == 'black': return (0,0,0,1.0)
    if t.startswith('#'):
        h = t[1:]
        if len(h) in (3,4): h = ''.join(ch*2 for ch in h)
        r,g,b = int(h[0:2],16), int(h[2:4],16), int(h[4:6],16)
        a = int(h[6:8],16)/255 if len(h) == 8 else 1.0
        return (r,g,b,a)
    nums = [float(x) for x in re.findall(r'[\d.]+', t)]
    return (nums[0], nums[1], nums[2], nums[3] if len(nums) > 3 else 1.0)

def fmt(r,g,b,a):
    r,g,b = [max(0,min(255,round(x))) for x in (r,g,b)]
    if a >= 0.999: return '#%02x%02x%02x' % (r,g,b)
    return 'rgba(%d,%d,%d,%s)' % (r,g,b,('%.3f' % a).rstrip('0').rstrip('.'))

def hls(r,g,b): return colorsys.rgb_to_hls(r/255,g/255,b/255)
def rgb(h,l,s): return tuple(x*255 for x in colorsys.hls_to_rgb(h,l,s))

NAVY_H = 220/360
def map_color(tok, kind):
    r,g,b,a = to_rgba(tok)
    h,l,s = hls(r,g,b)
    if kind == 'bg':
        if a < 0.35:
            if l < 0.5 and 0 < a <= 0.15:  # teinte sombre légère sur fond clair -> teinte claire légère
                return fmt(233,223,198,min(a*1.4,0.2))
            return None
        if l >= 0.55:
            if s < 0.3 or l > 0.93:
                L = max(0.085, 0.175 - (1-l)*0.5)
                return fmt(*rgb(NAVY_H, L, 0.34), a)
            L = 0.17 + (1-l)*0.25
            return fmt(*rgb(h, min(L,0.24), min(s,0.28)), a)
        return None
    if kind == 'text':
        if l < 0.6:
            L = 0.93 - l*0.55
            S = min(s, 0.55)
            if s < 0.15: h, S = 40/360, 0.25  # encre neutre -> parchemin
            return fmt(*rgb(h, L, S), a)
        return None
    if kind == 'border':
        if l >= 0.55:
            if a < 0.35: return None
            if s < 0.3 or l > 0.93:
                return fmt(*rgb(NAVY_H, 0.27 + (1-l)*0.15, 0.25), a)
            return fmt(*rgb(h, 0.32, min(s,0.35)), a)
        if l >= 0.35: return None
        if a < 0.5:
            return fmt(233,223,198,min(a*1.3,0.45))
        return fmt(*rgb(h, 0.62 - l*0.3, min(s,0.5)), a)
    if kind == 'shadow':
        if l >= 0.55 and a >= 0.35:
            return map_color(tok, 'border')
        return None
    return None

def kind_of(p):
    if p in ('color','fill','stroke','caret-color','text-decoration-color','-webkit-text-fill-color','text-emphasis-color','column-rule-color'): return 'text'
    if p.startswith('background'): return 'bg'
    if p.startswith('border') or p.startswith('outline'): return 'border'
    if p in ('box-shadow','text-shadow'): return 'shadow'
    return None

PLATE = ':not(:where(.schema:not(.qcm-boite,.tr-card),.schema:not(.qcm-boite,.tr-card) *,.g1-pl-fond,.g1-pl-fond *,.g1-agr))'
def wrap_sel(sel):
    parts = []
    for s in split_top(sel):
        s = s.strip()
        if not s: continue
        if s.startswith('html'):
            # html.mo .x / html:not(.y) ...
            m = re.match(r'(html(?:[.:\[][^ ]*)?)(.*)', s)
            base, rest = m.group(1), m.group(2)
            s2 = base + '[data-theme="dark"]' + rest
        elif s.startswith(':root'):
            s2 = 'html[data-theme="dark"]' + s[5:]
        elif s.startswith('body'):
            s2 = 'html[data-theme="dark"] ' + s
        else:
            s2 = 'html[data-theme="dark"] ' + s
        # exclusion des planches (schémas, cartes)
        pe = re.search(r'::?(before|after|placeholder|selection|marker|-webkit-[a-z-]+)$', s2)
        if pe and s2 != 'html[data-theme="dark"]':
            s2 = s2[:pe.start()] + PLATE + s2[pe.start():]
        elif not re.search(r'html\[data-theme="dark"\]$', s2) and not s2.endswith(' body'):
            s2 = s2 + PLATE
        parts.append(s2)
    return ','.join(parts)

def split_top(sel):
    out, d, cur = [], 0, ''
    for ch in sel:
        if ch in '([': d += 1
        elif ch in ')]': d -= 1
        if ch == ',' and d == 0: out.append(cur); cur = ''
        else: cur += ch
    out.append(cur); return out

ROLE = {'slate':'t-slate','slate-2':'t-slate-2','hist':'t-hist','geo':'t-geo','gold':'t-gold','gold-2':'t-gold-2',
        'paper':'t-paper','paper-2':'t-paper','paper-3':'t-paper','mo-ink':'t-slate','mo-wine':'t-hist','mo-sea':'t-geo','mo-gold':'t-gold'}
def transform(prop, val):
    k = kind_of(prop)
    if not k: return None
    changed = False
    if k in ('text','border'):
        def rv(m):
            nonlocal changed
            name = m.group(1)
            if name in ROLE and not (k == 'border' and name.startswith('paper')):
                changed = True
                return 'var(--%s)' % ROLE[name]
            return m.group(0)
        val = re.sub(r'var\(--([a-z0-9-]+)(?:\s*,\s*[^()]*)?\)', rv, val)
    # couleurs dures hors des var(...)
    if re.search(r'var\(--[a-z0-9-]+\s*,', val):
        val2 = re.sub(r'var\(--[a-z0-9-]+\s*,[^()]*\)', lambda m: m.group(0).replace('#','\x00'), val)
    else:
        val2 = val
    def rep(m):
        nonlocal changed
        kk = k
        if k == 'bg' and 'gradient' in val: kk = 'bg'
        r = map_color(m.group(0), kk)
        if r is None: return m.group(0)
        changed = True; return r
    nv = COL.sub(rep, val2).replace('\x00', '#')
    return nv if changed else None

def generate(css):
    rules = parse(css)
    last = {}
    order = []
    for med, sel, decls in rules:
        if any('print' in m for m in med): continue
        for p, v in decls:
            key = (med, sel, p)
            if key not in last: order.append(key)
            last[key] = v
    # regrouper par (media, selector)
    groups = {}
    gorder = []
    for key in order:
        med, sel, p = key
        nv = transform(p, last[key])
        if nv is None: continue
        g = (med, sel)
        if g not in groups: groups[g] = []; gorder.append(g)
        groups[g].append((p, nv))
    out = []
    for g in gorder:
        med, sel = g
        body = ';'.join('%s:%s' % (p, v) for p, v in groups[g])
        rule = '%s{%s}' % (wrap_sel(sel), body)
        for m in reversed(med): rule = '%s{%s}' % (m, rule)
        out.append(rule)
    return '\n'.join(out)

if __name__ == '__main__':
    css = open(sys.argv[1], encoding='utf-8').read()
    print(generate(css))

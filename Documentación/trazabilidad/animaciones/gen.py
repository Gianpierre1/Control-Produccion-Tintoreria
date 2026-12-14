import os, sys
T = 14.0
OUT = os.path.dirname(os.path.abspath(__file__))
FAB, FAB2, LBL, CU, CHIP, THR, INK, MUT, ACC = "#dde5ee", "#c3cfdc", "#ffffff", "#b83d0a", "#0f4c5c", "#2563eb", "#14202e", "#4a5868", "#0f766e"
PH = [(0.0, 3.4), (3.6, 6.9), (7.1, 10.4), (10.6, 13.7)]  # ventanas de cada paso

class Scene:
    def __init__(self, name, captions):
        self.name, self.captions, self.css, self.body = name, captions, [], []
    def kf(self, id, stops, ease="ease-in-out"):
        s = "".join("%.3f%%{%s}" % (t / T * 100, ";".join("%s:%s" % kv for kv in d.items())) for t, d in stops)
        self.css.append("@keyframes k_%s{%s}#%s{animation:k_%s %ss %s infinite}" % (id, s, id, id, T, ease))
    def vis(self, id, t0, t1, fade=0.45):
        st = [(0, {"opacity": 0})]
        if t0 > 0: st.append((t0, {"opacity": 0}))
        st.append((t0 + fade, {"opacity": 1}))
        if t1 >= T - 0.5:
            st.append((T - 0.4, {"opacity": 1}))
        else:
            st += [(t1, {"opacity": 1}), (t1 + fade, {"opacity": 0})]
        st.append((T, {"opacity": 0}))
        self.kf(id, st)
    def move(self, id, pts, extra_vis=None):
        # pts: [(t, x, y)]; antes del primero y después del último queda quieto; vuelve al inicio al final
        st = [(0, {"transform": "translate(%spx,%spx)" % (pts[0][1], pts[0][2])})]
        for t, x, y in pts:
            st.append((t, {"transform": "translate(%spx,%spx)" % (x, y)}))
        st.append((T - 0.4, {"transform": "translate(%spx,%spx)" % (pts[-1][1], pts[-1][2])}))
        st.append((T, {"transform": "translate(%spx,%spx)" % (pts[0][1], pts[0][2])}))
        self.kf(id, st)
    def add(self, s):
        self.body.append(s)
    def html(self):
        caps = ""
        for i, c in enumerate(self.captions):
            caps += '<div class="cap" id="c%d">%d · %s</div>' % (i + 1, i + 1, c)
            self.vis("c%d" % (i + 1), PH[i][0] + (0.0 if i == 0 else 0.0), PH[i][1], 0.3)
        css = "".join(self.css)
        return ("<!doctype html><html><head><meta charset='utf-8'><style>"
                "html,body{margin:0;width:1000px;height:560px;background:#f2f5f8;overflow:hidden;font-family:Arial,Helvetica,sans-serif}"
                "svg{position:absolute;left:0;top:0}.cap{position:absolute;left:32px;right:32px;bottom:26px;font-size:32px;font-weight:700;color:#14202e;opacity:0}"
                "#bar{position:absolute;left:0;bottom:0;height:8px;background:#0f766e;width:0;animation:bar %ss linear infinite}"
                "@keyframes bar{from{width:0}to{width:1000px}}"
                "@keyframes pulse{0%%,100%%{opacity:.15}50%%{opacity:1}}.w{animation:pulse 1.1s ease-in-out infinite;fill:none;stroke:%s;stroke-width:5;stroke-linecap:round}.w2{animation-delay:.2s}.w3{animation-delay:.4s}"
                "@keyframes glow{0%%,100%%{opacity:.1;transform:scale(.8)}50%%{opacity:.5;transform:scale(1.2)}}.gl{fill:%s;animation:glow 1s ease-in-out infinite;transform-box:fill-box;transform-origin:center}"
                "%s</style></head><body><svg width='1000' height='470' viewBox='0 0 1000 470' xmlns='http://www.w3.org/2000/svg'>%s</svg>%s<div id='bar'></div></body></html>"
                ) % (T, ACC, ACC, css, "".join(self.body), caps)

def zig(x1, x2, y, a=9, step=18):
    d, x, up = "M%d %d" % (x1, y), x1, True
    while x < x2:
        x += step; d += " L%d %d" % (x, y - a if up else y + a); up = not up
    return d

def tag(cx, cy, half=110, w=26, h=20, a=7):
    return ('<path d="%s" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"/><path d="%s" fill="none" stroke="%s" stroke-width="3" stroke-linejoin="round"/>'
            '<rect x="%d" y="%d" width="%d" height="%d" rx="3" fill="%s"/>') % (
        zig(cx - half, cx - w // 2, cy, a, 14), CU, zig(cx + w // 2, cx + half, cy, a, 14), CU, cx - w // 2, cy - h // 2, w, h, CHIP)

def reader(x, y, label=True):
    r = '<rect x="%d" y="%d" width="90" height="110" rx="10" fill="#fff" stroke="%s" stroke-width="2"/><text x="%d" y="%d" font-size="22" font-weight="700" text-anchor="middle" fill="%s">Lector</text>' % (x, y, MUT, x + 45, y + 62, INK)
    return r

def waves(x, y):
    return ('<path class="w" d="M%d %d q16 24 0 48"/><path class="w w2" d="M%d %d q28 40 0 80"/><path class="w w3" d="M%d %d q40 56 0 112"/>') % (x, y - 24, x + 22, y - 40, x + 44, y - 56)

def shirt(t="FAB"):
    return '<path d="M390 70 L450 50 Q500 85 550 50 L610 70 L690 150 L635 190 L610 160 V420 H390 V160 L365 190 L310 150 Z" fill="%s" stroke="%s" stroke-width="2"/>' % (FAB, MUT)

# ---------- 1 botón PPS ----------
def s_boton():
    s = Scene("boton", ["El botón con chip se coloca en una zona oculta", "La botonera lo cose con pocas puntadas", "Viaja con la prenda y se lee en los puntos de control", "En acabados se corta el hilo y el botón vuelve al pool"])
    s.add('<g id="unit"><rect x="210" y="70" width="440" height="330" rx="14" fill="%s" stroke="%s" stroke-width="2"/>' % (FAB, MUT))
    s.add('<rect id="zone" x="270" y="300" width="160" height="70" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="8 6"/><text id="zt" x="280" y="292" font-size="22" fill="%s">zona oculta</text>' % (MUT, MUT))
    s.vis("zone", 0.2, 3.4); s.vis("zt", 0.2, 3.4)
    s.add('<g id="st"><path d="M344 332 L356 346 M356 332 L344 346 M344 339 H356" stroke="%s" stroke-width="3" stroke-linecap="round" fill="none"/></g>' % THR)
    s.vis("st", 4.6, 11.2)
    s.add('<g id="btn"><circle cx="350" cy="130" r="30" fill="#3b4552" stroke="%s" stroke-width="2"/><circle cx="342" cy="130" r="4" fill="%s"/><circle cx="358" cy="130" r="4" fill="%s"/><rect x="342" y="140" width="16" height="9" rx="2" fill="#5eead4"/></g>' % (INK, FAB, FAB))
    s.move("btn", [(0.5, 0, 0), (3.2, 0, 207), (10.9, 0, 207), (12.9, 465, -30)])
    s.add('<g id="nd"><path d="M350 250 V310" stroke="%s" stroke-width="4"/><path d="M345 300 L350 318 L355 300 Z" fill="%s"/></g>' % (INK, INK))
    s.kf("nd", [(0, {"opacity": 0}), (3.6, {"opacity": 0}), (3.9, {"opacity": 1, "transform": "translate(0,-20px)"}), (4.4, {"opacity": 1, "transform": "translate(0,22px)"}), (4.9, {"opacity": 1, "transform": "translate(0,-20px)"}), (5.4, {"opacity": 1, "transform": "translate(0,22px)"}), (5.9, {"opacity": 1, "transform": "translate(0,-20px)"}), (6.5, {"opacity": 0, "transform": "translate(0,-40px)"}), (T, {"opacity": 0})])
    s.add('<g id="holes"><circle cx="344" cy="339" r="4" fill="%s"/><circle cx="356" cy="339" r="4" fill="%s"/></g>' % (MUT, MUT))
    s.vis("holes", 12.4, T)
    s.add('</g>')
    s.kf("unit", [(0, {"transform": "translate(0,0)"}), (7.0, {"transform": "translate(0,0)"}), (8.2, {"transform": "translate(-130px,0) scale(.9)"}), (10.4, {"transform": "translate(-130px,0) scale(.9)"}), (11.2, {"transform": "translate(0,0)"}), (T, {"transform": "translate(0,0)"})])
    s.add('<g id="rd"><rect x="770" y="170" width="150" height="130" rx="10" fill="#fff" stroke="%s" stroke-width="2"/><text x="845" y="245" font-size="26" font-weight="700" text-anchor="middle" fill="%s">Lector</text></g>' % (MUT, INK))
    s.vis("rd", 7.1, 10.4)
    s.add('<g id="wv">' + waves(740, 235) + '</g>'); s.vis("wv", 8.6, 10.4)
    s.add('<g id="sc"><path d="M320 335 L380 385 M380 335 L320 385" stroke="%s" stroke-width="5" stroke-linecap="round"/><circle cx="350" cy="360" r="6" fill="%s"/></g>' % (CU, CU))
    s.kf("sc", [(0, {"opacity": 0, "transform": "rotate(0)"}), (10.7, {"opacity": 0}), (11.0, {"opacity": 1, "transform": "scale(1)"}), (11.4, {"opacity": 1, "transform": "scale(1.15)"}), (11.8, {"opacity": 1, "transform": "scale(1)"}), (12.3, {"opacity": 0}), (T, {"opacity": 0})])
    s.add('<g id="pool"><rect x="700" y="30" width="230" height="110" rx="12" fill="#fff" stroke="%s" stroke-width="2"/><text x="815" y="62" font-size="24" font-weight="700" text-anchor="middle" fill="%s">Pool de botones</text><circle cx="760" cy="100" r="16" fill="#3b4552"/><circle cx="815" cy="100" r="16" fill="#3b4552"/><circle cx="870" cy="100" r="16" fill="#3b4552"/></g>' % (MUT, INK))
    s.vis("pool", 11.8, T)
    return s

# ---------- 2 Soft Fabric ----------
def s_softfabric():
    s = Scene("softfabric", ["Etiqueta de tela con el RFID dentro", "Se cose por los bordes con la máquina de coser", "Por dentro: chip y antena entre capas de tela", "El lector la lee y obtiene su número"])
    s.add('<rect x="260" y="60" width="600" height="340" rx="14" fill="%s" stroke="%s" stroke-width="2"/><text x="280" y="92" font-size="22" fill="%s">Interior de la prenda</text>' % (FAB, MUT, MUT))
    s.add('<g id="lab"><rect x="430" y="195" width="280" height="60" rx="6" fill="%s" stroke="%s" stroke-width="2"/>%s</g>' % (LBL, MUT, tag(570, 225, 120)))
    s.move("lab", [(0.4, 0, -180), (3.0, 0, 0)])
    s.add('<rect id="sti" x="422" y="187" width="296" height="76" rx="8" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="9 7"/>' % THR); s.vis("sti", 3.8, T)
    s.add('<g id="xs"><rect x="610" y="270" width="340" height="190" rx="10" fill="#fff" stroke="%s" stroke-width="2"/>' % MUT +
          '<rect x="630" y="295" width="300" height="24" fill="%s"/><rect x="630" y="319" width="300" height="12" fill="%s"/><path d="M640 325 H730 M830 325 H920" stroke="%s" stroke-width="3"/><rect x="730" y="318" width="100" height="14" fill="%s"/><rect x="630" y="331" width="300" height="24" fill="%s"/><rect x="630" y="368" width="300" height="34" fill="%s"/>' % (LBL, FAB2, CU, CHIP, LBL, FAB) +
          '<text x="780" y="288" font-size="20" text-anchor="middle" fill="%s">cara</text><text x="780" y="425" font-size="20" text-anchor="middle" fill="%s">tela de la prenda</text><text x="780" y="448" font-size="20" text-anchor="middle" fill="%s">corte lateral (esquema)</text></g>' % (MUT, MUT, MUT))
    s.vis("xs", 7.2, 10.4)
    s.add('<g id="rd">' + reader(60, 170) + '</g>'); s.vis("rd", 10.7, T)
    s.add('<g id="wv">' + waves(170, 225) + '</g>'); s.vis("wv", 11.0, T)
    s.add('<ellipse id="gl" class="gl" cx="570" cy="225" rx="34" ry="26"/>'); s.vis("gl", 11.2, T)
    return s

# ---------- 3 Soft Knit overlock ----------
def s_softknit():
    s = Scene("softknit", ["Dos telas que se van a unir con el overlock", "La cinta con RFID se coloca entre las dos telas", "Las telas se juntan y atrapan la cinta", "El overlock cierra el borde y la cinta queda tapada"])
    s.add('<g id="A"><rect x="120" y="35" width="760" height="155" rx="6" fill="%s" fill-opacity=".9" stroke="%s" stroke-width="2"/><text x="136" y="68" font-size="22" fill="%s">Tela A</text></g>' % (FAB, MUT, MUT))
    s.add('<g id="B"><rect x="120" y="270" width="760" height="155" rx="6" fill="%s" fill-opacity=".9" stroke="%s" stroke-width="2"/><text x="136" y="408" font-size="22" fill="%s">Tela B</text></g>' % (FAB2, MUT, MUT))
    s.move("A", [(7.2, 0, 0), (9.0, 0, 48)]); s.move("B", [(7.2, 0, 0), (9.0, 0, -48)])
    s.add('<g id="tp"><rect x="120" y="221" width="760" height="18" rx="3" fill="%s" stroke="%s" stroke-width="1.5"/>%s</g>' % (LBL, MUT, tag(500, 230, 330, 30, 14, 5)))
    s.vis("tp", 3.8, T)
    s.add('<path id="zg" d="%s" pathLength="1" fill="none" stroke="%s" stroke-width="5" stroke-linejoin="round" stroke-dasharray="1 1"/>' % (zig(120, 880, 230, 20, 22), THR))
    s.kf("zg", [(0, {"stroke-dashoffset": 1, "opacity": 1}), (10.8, {"stroke-dashoffset": 1}), (12.9, {"stroke-dashoffset": 0, "opacity": 1}), (T - 0.4, {"stroke-dashoffset": 0, "opacity": 1}), (T, {"stroke-dashoffset": 1, "opacity": 0})], "linear")
    return s

# ---------- 4 Jacquard ----------
def s_jacquard():
    s = Scene("jacquard", ["Por delante: una etiqueta de marca tejida normal", "Dada la vuelta, el reverso lleva el chip y la antena", "Se cose en el cuello como una etiqueta de marca", "El lector la lee desde la prenda"])
    pat = "".join('<path d="M%d 330 L%d 130" stroke="%s" stroke-width="2"/>' % (x, x + 200, FAB2) for x in range(260, 720, 26))
    s.add('<g id="fr"><rect x="300" y="130" width="400" height="200" rx="10" fill="%s" stroke="%s" stroke-width="2"/><g clip-path="inset(0)">%s</g><rect x="360" y="190" width="280" height="80" rx="8" fill="#fff"/><text x="500" y="248" font-size="54" font-weight="800" text-anchor="middle" fill="%s">MARCA</text></g>' % (LBL, MUT, "", INK))
    s.add('<g id="bk"><rect x="300" y="130" width="400" height="200" rx="10" fill="%s" stroke="%s" stroke-width="2"/>%s<text x="500" y="320" font-size="20" text-anchor="middle" fill="%s">reverso</text></g>' % (FAB2, MUT, tag(500, 215, 150, 34, 26, 9), MUT))
    s.css.append("#fr,#bk{transform-box:fill-box;transform-origin:center}")
    s.kf("fr", [(0, {"transform": "scaleX(1)", "opacity": 1}), (3.8, {"transform": "scaleX(1)", "opacity": 1}), (4.6, {"transform": "scaleX(0)", "opacity": 1}), (4.61, {"opacity": 0}), (6.9, {"opacity": 0}), (T, {"opacity": 0, "transform": "scaleX(1)"})])
    s.kf("bk", [(0, {"transform": "scaleX(0)", "opacity": 0}), (4.6, {"transform": "scaleX(0)", "opacity": 0}), (4.61, {"opacity": 1}), (5.4, {"transform": "scaleX(1)", "opacity": 1}), (6.9, {"opacity": 1}), (7.6, {"opacity": 0}), (T, {"opacity": 0, "transform": "scaleX(0)"})])
    s.add('<g id="sh">' + shirt() + '<text x="500" y="300" font-size="22" text-anchor="middle" fill="%s">cuello (interior)</text><rect x="468" y="72" width="64" height="36" rx="4" fill="#fff" stroke="%s" stroke-width="2"/><text x="500" y="97" font-size="14" font-weight="800" text-anchor="middle" fill="%s">MARCA</text></g>' % (MUT, MUT, INK))
    s.vis("sh", 7.1, T)
    s.add('<rect id="sti" x="462" y="66" width="76" height="48" rx="5" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="7 5"/>' % THR); s.vis("sti", 8.8, T)
    s.add('<g id="rd">' + reader(60, 120) + '</g>'); s.vis("rd", 10.7, T)
    s.add('<g id="wv">' + waves(170, 180) + '</g>'); s.vis("wv", 11.0, T)
    return s

# ---------- 5 Etiqueta de cuidado ----------
def s_cuidado():
    s = Scene("cuidado", ["Cinta blanda con el inlay RFID escondido dentro", "Se imprimen los datos por fuera con la impresora", "Se cose en la prenda, por ejemplo en la costura lateral", "El lector la lee y obtiene su número"])
    s.add('<g id="rb"><rect x="250" y="140" width="500" height="170" rx="8" fill="%s" stroke="%s" stroke-width="2"/>%s</g>' % (LBL, MUT, tag(500, 280, 200, 30, 22, 8)))
    s.kf("rb", [(0, {"opacity": 1}), (7.0, {"opacity": 1}), (7.6, {"opacity": 0}), (T, {"opacity": 0})])
    for i, (txt, y) in enumerate([("TALLA  M", 190), ("100 % algodón", 226), ("Lote 4821 · Orden 0305", 262)]):
        s.add('<text id="tx%d" x="280" y="%d" font-size="30" font-weight="700" fill="%s">%s</text>' % (i, y, INK, txt))
        s.kf("tx%d" % i, [(0, {"opacity": 0}), (4.0 + i * 0.8, {"opacity": 0}), (4.4 + i * 0.8, {"opacity": 1}), (7.0, {"opacity": 1}), (7.6, {"opacity": 0}), (T, {"opacity": 0})])
    s.add('<rect id="pr" x="250" y="105" width="70" height="22" rx="4" fill="%s"/>' % INK)
    s.kf("pr", [(0, {"opacity": 0}), (3.7, {"opacity": 0}), (3.9, {"opacity": 1, "transform": "translateX(0)"}), (6.7, {"opacity": 1, "transform": "translateX(430px)"}), (7.0, {"opacity": 0}), (T, {"opacity": 0})])
    s.add('<g id="sh2">' + shirt() + '<rect x="632" y="215" width="26" height="76" rx="3" fill="#fff" stroke="%s" stroke-width="2"/><path d="M628 211 V295 M662 211 V295" stroke="%s" stroke-width="3" stroke-dasharray="7 5" id="sti"/><text x="440" y="250" font-size="22" text-anchor="end" fill="%s">costura lateral</text></g>' % (MUT, THR, MUT))
    s.vis("sh2", 7.2, T)
    s.css.append("#sti{opacity:1}")
    s.add('<g id="rd">' + reader(60, 170) + '</g>'); s.vis("rd", 10.7, T)
    s.add('<g id="wv">' + waves(170, 225) + '</g>'); s.vis("wv", 11.0, T)
    return s

# ---------- 6 E-Thread ----------
def s_ethread():
    s = Scene("ethread", ["Un carrete de hilo; el chip va dentro del hilo", "Ampliado: chip y dos antenas dentro de la cubierta", "El hilo se cose a lo largo de una costura", "El overlock cierra la costura y el hilo queda oculto"])
    s.add('<g id="sp"><circle cx="170" cy="260" r="82" fill="#fff" stroke="%s" stroke-width="2"/><circle cx="170" cy="260" r="58" fill="none" stroke="%s" stroke-width="3"/><circle cx="170" cy="260" r="38" fill="none" stroke="%s" stroke-width="3"/><circle cx="170" cy="260" r="14" fill="#fff" stroke="%s" stroke-width="2"/>' % (MUT, THR, THR, MUT) +
          '<path d="M252 260 Q380 200 520 260 T800 260" fill="none" stroke="%s" stroke-width="5"/><rect x="513" y="255" width="14" height="10" rx="2" fill="%s"/><text x="170" y="378" font-size="22" text-anchor="middle" fill="%s">carrete de hilo</text></g>' % (THR, CHIP, MUT))
    s.kf("sp", [(0, {"opacity": 1}), (7.0, {"opacity": 1}), (7.6, {"opacity": 0}), (T, {"opacity": 0})])
    s.add('<g id="lens"><circle cx="520" cy="260" r="34" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="6 4"/><path d="M548 240 L735 120" stroke="%s" stroke-width="2" stroke-dasharray="6 4"/>' % (ACC, ACC) +
          '<circle cx="800" cy="120" r="110" fill="#fff" stroke="%s" stroke-width="3"/><rect x="700" y="92" width="200" height="56" rx="28" fill="%s" stroke="%s" stroke-width="2"/>' % (ACC, LBL, MUT) +
          '<path d="M728 120 H790 M810 120 H872" stroke="%s" stroke-width="4"/><rect x="788" y="106" width="24" height="28" rx="3" fill="%s"/>' % (CU, CHIP) +
          '<text x="800" y="186" font-size="22" font-weight="700" text-anchor="middle" fill="%s">chip</text><text x="745" y="72" font-size="22" text-anchor="middle" fill="%s">antena</text><text x="858" y="72" font-size="22" text-anchor="middle" fill="%s">antena</text></g>' % (INK, INK, INK))
    s.vis("lens", 3.8, 7.0)
    s.add('<g id="seam"><rect x="150" y="50" width="700" height="170" rx="6" fill="%s" stroke="%s" stroke-width="2" id="sa"/><rect x="150" y="270" width="700" height="170" rx="6" fill="%s" stroke="%s" stroke-width="2" id="sb"/>' % (FAB, MUT, FAB2, MUT) +
          '<path d="M150 245 H850" stroke="%s" stroke-width="5"/><rect x="488" y="239" width="24" height="12" rx="2" fill="%s"/></g>' % (THR, CHIP))
    s.vis("seam", 7.2, T)
    s.add('<path id="zg" d="%s" pathLength="1" fill="none" stroke="%s" stroke-width="5" stroke-linejoin="round" stroke-dasharray="1 1"/>' % (zig(150, 850, 245, 20, 22), INK))
    s.kf("zg", [(0, {"stroke-dashoffset": 1, "opacity": 1}), (10.8, {"stroke-dashoffset": 1}), (12.9, {"stroke-dashoffset": 0, "opacity": 1}), (T - 0.4, {"stroke-dashoffset": 0, "opacity": 1}), (T, {"stroke-dashoffset": 1, "opacity": 0})], "linear")
    return s

# ---------- 7 LinTRAK ----------
def s_lintrak():
    s = Scene("lintrak", ["El dobladillo forma una bolsa donde irá la tira", "La tira RFID se mete en el dobladillo", "Se cierra con costura y la tira queda atrapada", "Variante: termosellada con calor y presión, sin coser"])
    s.add('<g id="g1"><rect x="230" y="50" width="540" height="370" rx="14" fill="%s" stroke="%s" stroke-width="2"/><rect x="230" y="320" width="540" height="100" fill="%s" stroke="%s" stroke-width="2"/><path d="M230 320 H770" stroke="%s" stroke-width="2" stroke-dasharray="8 6"/><text x="250" y="352" font-size="22" fill="%s">Dobladillo (bolsa)</text></g>' % (FAB, MUT, FAB2, MUT, MUT, MUT))
    s.add('<g id="stp"><rect x="400" y="350" width="280" height="44" rx="6" fill="%s" stroke="%s" stroke-width="2"/>%s</g>' % (LBL, MUT, tag(540, 372, 125, 26, 18, 6)))
    s.move("stp", [(0.5, 330, -10), (3.8, 330, -10), (6.4, 0, 0)])
    s.add('<path id="sti" d="M230 412 H770 M230 328 H770" stroke="%s" stroke-width="3" stroke-dasharray="9 7" fill="none"/>' % THR); s.vis("sti", 7.5, T)
    s.kf("g1", [(0, {"opacity": 1}), (10.4, {"opacity": 1}), (11.0, {"opacity": 0}), (T - 0.4, {"opacity": 0}), (T, {"opacity": 1})])
    s.kf("stp", [(0, {"transform": "translate(330px,-10px)"}), (3.8, {"transform": "translate(330px,-10px)"}), (6.4, {"transform": "translate(0,0)"}), (10.4, {"transform": "translate(0,0)", "opacity": 1}), (11.0, {"opacity": 0}), (T - 0.4, {"opacity": 0, "transform": "translate(0,0)"}), (T, {"opacity": 1, "transform": "translate(330px,-10px)"})])
    s.kf("sti", [(0, {"opacity": 0}), (7.5, {"opacity": 0}), (8.1, {"opacity": 1}), (10.4, {"opacity": 1}), (11.0, {"opacity": 0}), (T, {"opacity": 0})])
    s.add('<g id="hs"><rect x="230" y="190" width="540" height="240" rx="12" fill="%s" stroke="%s" stroke-width="2"/><rect x="360" y="290" width="280" height="44" rx="6" fill="%s" stroke="%s" stroke-width="2"/>%s</g>' % (FAB, MUT, LBL, MUT, tag(500, 312, 125, 26, 18, 6)))
    s.vis("hs", 10.8, T)
    s.add('<g id="pre"><rect x="340" y="40" width="320" height="90" rx="10" fill="%s"/><text x="500" y="94" font-size="28" font-weight="700" text-anchor="middle" fill="#fff">Prensa con calor</text></g>' % INK)
    s.kf("pre", [(0, {"opacity": 0, "transform": "translateY(-60px)"}), (11.0, {"opacity": 0, "transform": "translateY(-60px)"}), (11.6, {"opacity": 1, "transform": "translateY(-20px)"}), (12.6, {"opacity": 1, "transform": "translateY(130px)"}), (13.4, {"opacity": 1, "transform": "translateY(130px)"}), (T, {"opacity": 0, "transform": "translateY(-60px)"})])
    s.add('<g id="ht"><path d="M410 260 q8 12 0 24 M500 260 q8 12 0 24 M590 260 q8 12 0 24" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/></g>' % CU)
    s.kf("ht", [(0, {"opacity": 0}), (12.6, {"opacity": 0}), (12.9, {"opacity": 1}), (T - 0.4, {"opacity": 1}), (T, {"opacity": 0})])
    return s

SCENES = [s_boton, s_softfabric, s_softknit, s_jacquard, s_cuidado, s_ethread, s_lintrak]
if __name__ == "__main__":
    for f in SCENES:
        sc = f()
        open(os.path.join(OUT, sc.name + ".html"), "w", encoding="utf-8").write(sc.html())
        print(sc.name)

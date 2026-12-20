"""Animated profile banner (SVG). render(stats) -> str. Regenerated hourly with live numbers."""
import random

FIELDS = [  # (title, subtitle, icon)
    ("Artificial Intelligence", "ML · DL · LLMs · Agents", "ai"),
    ("Cybersecurity", "DDoS · IDS · AppSec", "shield"),
    ("Networks", "SDN · IoT · Cloud", "globe"),
    ("Quantum", "QC · QML · Post-quantum", "atom"),
    ("Electrical Eng.", "Power · Control · Embedded", "bolt"),
    ("Mechanical Eng.", "CAD/CAE · FEA · Robotics", "gear"),
    ("Software", "Desktop · Android · Web", "code"),
    ("Research", "Papers · Open source", "flask"),
]
ROLES = ["Researcher &amp; Engineer", "پژوهشگر و مهندس", "研究员与工程师", "Исследователь и инженер"]
TECH = ("Python · TensorFlow · PyTorch · scikit-learn · Qiskit · PennyLane · MATLAB · Simulink · LabVIEW · Altium · "
        "Arduino · ESP32 · STM32 · PLC · SolidWorks · CATIA · ANSYS · AutoCAD · ROS · C++ · C# · Java · Kotlin · Go · "
        "Rust · TypeScript · Three.js · PyQt6 · FastAPI · Docker · Kubernetes · Linux · Wireshark · Nmap · OWASP ZAP · "
        "Cisco · GNS3 · Mininet · SDN · IoT · LLMs · Hugging Face · OpenCV · ")

ICONS = {  # drawn in a 24x24 box, stroke-based
    "ai": '<circle cx="5" cy="6" r="2"/><circle cx="5" cy="18" r="2"/><circle cx="19" cy="12" r="2"/><circle cx="12" cy="12" r="2"/>'
          '<path d="M7 6.8 10.3 11M7 17.2 10.3 13M14 12h3"/>',
    "shield": '<path d="M12 2 20 5v6c0 5-3.4 9.3-8 11-4.6-1.7-8-6-8-11V5z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    "globe": '<circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4" ry="9.5"/><path d="M2.5 12h19M4 7h16M4 17h16"/>',
    "atom": '<circle cx="12" cy="12" r="1.8" fill="#BFDBFE"/><ellipse cx="12" cy="12" rx="10" ry="4"/>'
            '<ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="10" ry="4" transform="rotate(120 12 12)"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    "gear": '<g class="spin12"><circle cx="12" cy="12" r="3.2"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>'
            '<circle cx="12" cy="12" r="7"/></g>',
    "code": '<path d="m8 7-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
    "flask": '<path d="M9 2h6M10 2v6L4.5 18.5A2.2 2.2 0 0 0 6.4 22h11.2a2.2 2.2 0 0 0 1.9-3.5L14 8V2"/><path d="M7 15h10"/>',
}


def fmt(n):
    return f"{n:,}"


def render(stats):
    rnd = random.Random(7)
    W, H = 1280, 500
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Hamid Yarali">']
    o.append("""<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#040A17"/><stop offset=".55" stop-color="#0A1D42"/><stop offset="1" stop-color="#0E2F6E"/></linearGradient>
<linearGradient id="shine" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="600" y2="0">
  <stop offset="0" stop-color="#FFFFFF"/><stop offset=".42" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#93C5FD"/><stop offset=".58" stop-color="#FFFFFF"/><stop offset="1" stop-color="#FFFFFF"/>
  <animateTransform attributeName="gradientTransform" type="translate" from="-700 0" to="900 0" dur="5s" repeatCount="indefinite"/>
</linearGradient>
<linearGradient id="hex" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#60A5FA"/><stop offset="1" stop-color="#1E3A8A"/></linearGradient>
<linearGradient id="card" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0F1E3D" stop-opacity=".92"/><stop offset="1" stop-color="#0B1530" stop-opacity=".92"/></linearGradient>
<linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="#040A17"/><stop offset=".06" stop-color="#040A17" stop-opacity="0"/><stop offset=".94" stop-color="#040A17" stop-opacity="0"/><stop offset="1" stop-color="#040A17"/></linearGradient>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#93C5FD" stroke-opacity=".06"/></pattern>
<clipPath id="clip"><rect width="1280" height="500" rx="22"/></clipPath>
<style>
.f{font-family:'Segoe UI',Inter,'Helvetica Neue',Arial,'Microsoft YaHei','PingFang SC',Tahoma,sans-serif}
.a1{animation:drift1 16s ease-in-out infinite alternate}.a2{animation:drift2 19s ease-in-out infinite alternate}.a3{animation:drift3 13s ease-in-out infinite alternate}
@keyframes drift1{to{transform:translate(260px,80px)}}@keyframes drift2{to{transform:translate(-300px,-60px)}}@keyframes drift3{to{transform:translate(120px,-120px)}}
.gridmove{animation:gm 20s linear infinite}@keyframes gm{to{transform:translate(40px,40px)}}
.p{animation:rise linear infinite}@keyframes rise{from{transform:translateY(0);opacity:0}10%{opacity:.9}90%{opacity:.9}to{transform:translateY(-520px);opacity:0}}
.trace{stroke-dasharray:60 900;animation:flow 6s linear infinite}@keyframes flow{from{stroke-dashoffset:960}to{stroke-dashoffset:0}}
.in{animation:in 1s cubic-bezier(.2,.8,.2,1) both}@keyframes in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.role{opacity:0;animation:role 12s infinite}@keyframes role{0%{opacity:0;transform:translateY(10px)}4%,22%{opacity:1;transform:none}26%,100%{opacity:0;transform:translateY(-10px)}}
.card rect.b{animation:hl 8s infinite}@keyframes hl{0%,100%{stroke:#1E3A8A;stroke-opacity:.9}5%,12%{stroke:#60A5FA;stroke-opacity:1}}
.card .ic{animation:icg 8s infinite}@keyframes icg{0%,100%{fill:#1E3A8A}5%,12%{fill:#2563EB}}
.spin{animation:spin 30s linear infinite;transform-origin:1105px 205px}.spinr{animation:spin 18s linear infinite reverse;transform-origin:1105px 205px}
.spin12{animation:spin 6s linear infinite;transform-origin:12px 12px}@keyframes spin{to{transform:rotate(360deg)}}
.dot{animation:blink 1.6s ease-in-out infinite}@keyframes blink{50%{opacity:.25}}
.ticker{animation:tick 70s linear infinite}@keyframes tick{to{transform:translateX(-2800px)}}
.num{animation:pop 4s ease-in-out infinite}@keyframes pop{0%,100%{fill:#FFFFFF}50%{fill:#BFDBFE}}
</style>
</defs>
<g clip-path="url(#clip)">
<rect width="1280" height="500" fill="url(#bg)"/>
<g filter="url(#blur)" opacity=".75">
  <ellipse class="a1" cx="250" cy="120" rx="260" ry="140" fill="#1D4ED8"/>
  <ellipse class="a2" cx="1000" cy="380" rx="300" ry="150" fill="#0EA5E9" opacity=".55"/>
  <ellipse class="a3" cx="700" cy="60" rx="220" ry="110" fill="#3B82F6" opacity=".5"/>
</g>
<rect class="gridmove" x="-40" y="-40" width="1360" height="580" fill="url(#grid)"/>""")
    # circuit traces with travelling light
    for d, dl in [("M0 470 H220 L260 430 H520", 0), ("M1280 30 H1060 L1020 70 H760", 2), ("M0 20 H140 L180 60 H360", 4),
                  ("M1280 470 H1120 L1080 430 H880", 1)]:
        o.append(f'<path d="{d}" fill="none" stroke="#1E3A8A" stroke-width="1.5"/>'
                 f'<path class="trace" d="{d}" fill="none" stroke="#93C5FD" stroke-width="2" style="animation-delay:{dl}s"/>')
    # particles
    for _ in range(46):
        x, y, r = rnd.randint(0, W), rnd.randint(260, 560), rnd.choice([1, 1.2, 1.6, 2])
        o.append(f'<circle class="p" cx="{x}" cy="{y}" r="{r}" fill="#BFDBFE" style="animation-duration:{rnd.uniform(9, 20):.1f}s;'
                 f'animation-delay:-{rnd.uniform(0, 20):.1f}s"/>')

    # header text
    o.append('<g class="f">')
    o.append('<g class="in"><rect x="60" y="34" width="292" height="30" rx="15" fill="#0F2A5C" stroke="#3B82F6" stroke-opacity=".7"/>'
             '<circle class="dot" cx="80" cy="49" r="5" fill="#60A5FA"/>'
             '<text x="94" y="54" font-size="13" font-weight="700" fill="#BFDBFE" letter-spacing="1.2">OPEN TO RESEARCH COLLABORATION</text></g>')
    o.append('<text x="58" y="128" font-size="74" font-weight="800" fill="url(#shine)" letter-spacing="1" class="in" style="animation-delay:.15s">Hamid Yarali</text>')
    for i, role in enumerate(ROLES):
        o.append(f'<text class="role" x="62" y="168" font-size="25" font-weight="600" fill="#93C5FD" style="animation-delay:{i * 3}s">{role}</text>')

    # field cards
    cw, ch, gap, x0, y0 = 208, 66, 14, 60, 196
    for i, (title, sub, ic) in enumerate(FIELDS):
        cx, cy = x0 + (i % 4) * (cw + gap), y0 + (i // 4) * (ch + gap)
        o.append(f'<g class="card in" style="animation-delay:{.3 + i * .08:.2f}s">'
                 f'<rect class="b" x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="14" fill="url(#card)" stroke="#1E3A8A" stroke-width="1.5" style="animation-delay:{i}s"/>'
                 f'<circle class="ic" cx="{cx + 32}" cy="{cy + ch / 2}" r="20" fill="#1E3A8A" style="animation-delay:{i}s"/>'
                 f'<g transform="translate({cx + 20} {cy + ch / 2 - 12})" fill="none" stroke="#E0F2FE" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[ic]}</g>'
                 f'<text x="{cx + 62}" y="{cy + 29}" font-size="{13 if len(title) > 16 else 15}" font-weight="700" fill="#FFFFFF">{title}</text>'
                 f'<text x="{cx + 62}" y="{cy + 48}" font-size="11" font-weight="600" fill="#94A3B8">{sub}</text></g>')

    # emblem: atom with orbiting electrons around HY hexagon
    ex, ey = 1105, 205
    o.append(f'<g class="spin" fill="none" stroke="#60A5FA" stroke-opacity=".35"><circle cx="{ex}" cy="{ey}" r="142" stroke-dasharray="3 9"/></g>')
    o.append(f'<g class="spinr" fill="none" stroke="#93C5FD" stroke-opacity=".18"><circle cx="{ex}" cy="{ey}" r="122" stroke-dasharray="40 20"/></g>')
    for k, rot in enumerate((0, 60, 120)):
        path = f"M{ex - 112} {ey} a112 40 0 1 0 224 0 a112 40 0 1 0 -224 0"
        o.append(f'<g transform="rotate({rot} {ex} {ey})"><path d="{path}" fill="none" stroke="#3B82F6" stroke-opacity=".55" stroke-width="1.4"/>'
                 f'<circle r="6" fill="#BFDBFE" filter="url(#glow)"><animateMotion dur="{3.2 + k * .7:.1f}s" repeatCount="indefinite" path="{path}"/></circle></g>')
    o.append(f'<polygon points="{ex},{ey - 52} {ex + 45},{ey - 26} {ex + 45},{ey + 26} {ex},{ey + 52} {ex - 45},{ey + 26} {ex - 45},{ey - 26}" '
             f'fill="url(#hex)" stroke="#DBEAFE" stroke-width="2" filter="url(#glow)"/>'
             f'<text x="{ex}" y="{ey + 13}" text-anchor="middle" font-size="38" font-weight="800" fill="#FFFFFF">HY</text>')

    # live stats
    items = [("Followers", stats["followers"]), ("Public repos", stats["repos"]), ("Stars", stats["stars"]),
             ("Contributions · 1y", stats["contributions"]), ("Languages", stats["languages"])]
    sw, sx, sy = 222, 60, 376
    for i, (label, val) in enumerate(items):
        x = sx + i * (sw + 12)
        o.append(f'<g class="in" style="animation-delay:{.9 + i * .1:.1f}s"><rect x="{x}" y="{sy}" width="{sw}" height="50" rx="12" fill="#0B1530" stroke="#1E3A8A"/>'
                 f'<text class="num" x="{x + sw / 2}" y="{sy + 25}" text-anchor="middle" font-size="22" font-weight="800" fill="#FFFFFF" style="animation-delay:{i * .5}s">{fmt(val)}</text>'
                 f'<text x="{x + sw / 2}" y="{sy + 42}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#93C5FD" letter-spacing="1.2">{label.upper()}</text></g>')

    # technology ticker
    o.append('<rect x="0" y="448" width="1280" height="52" fill="#030814" fill-opacity=".75"/><rect x="0" y="448" width="1280" height="1" fill="#1E3A8A"/>')
    o.append('<g class="ticker">' + ''.join(
        f'<text x="{k * 2800}" y="481" textLength="2800" lengthAdjust="spacing" font-size="15" font-weight="600" fill="#CBD5E1" xml:space="preserve">{TECH}</text>'
        for k in range(2)) + '</g>')
    o.append('<rect x="0" y="448" width="1280" height="52" fill="url(#fadeL)"/>')
    o.append("</g></g></svg>")
    return "\n".join(o)


if __name__ == "__main__":
    s = render({"followers": 14, "repos": 418, "stars": 492, "contributions": 2039, "languages": 17})
    assert s.count("<svg") == 1 and "Hamid Yarali" in s
    open("banner_preview.svg", "w", encoding="utf-8").write(s)

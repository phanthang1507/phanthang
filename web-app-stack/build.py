"""Sinh web-app-stack.svg.

Cách dùng:
    npm pack simple-icons && tar -xzf simple-icons-*.tgz
    python3 build.py package/icons
"""
import re
import sys
from pathlib import Path

ICONS = Path(sys.argv[1])
OUT = Path(__file__).with_name("web-app-stack.svg")

GREEN, PURPLE, BLUE, YELLOW, ORANGE = "#86efac", "#c084fc", "#7db2ff", "#fde862", "#fdac6a"

svg = []


def add(s):
    svg.append(s)


def text(x, y, s, size=18, color="#fff", weight=700, spacing=0):
    # letter-spacing cũng thêm khoảng trống sau chữ cuối, nên dịch nửa khoảng để căn giữa
    add(f'<text x="{x + spacing / 2}" y="{y}" font-size="{size}" fill="{color}" '
        f'font-weight="{weight}" letter-spacing="{spacing}" text-anchor="middle" '
        f'xml:space="preserve">{s}</text>')


def line(d, dashed=False):
    dash = ' stroke-dasharray="8 6"' if dashed else ""
    add(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="1.6"{dash}/>')


def arrow(x, y):
    add(f'<path d="M{x - 6} {y - 11}h12L{x} {y}z" fill="#fff"/>')


def logo(name, x, y, color, size=44):
    d = re.search(r'<path d="([^"]+)"', (ICONS / f"{name}.svg").read_text()).group(1)
    add(f'<path transform="translate({x - size / 2} {y - size / 2}) scale({size / 24})" '
        f'fill="{color}" d="{d}"/>')


def glow(color, body, width=3.5, fill="none"):
    add(f'<g filter="url(#glow)" fill="{fill}" stroke="{color}" stroke-width="{width}" '
        f'stroke-linecap="round" stroke-linejoin="round">{body}</g>')


def group(x, label, label_y, color, items, bar_y, icon_y, name_y):
    """Nhãn tầng, nhánh cây và các công cụ bên dưới."""
    text(x, label_y, label, 20, color, spacing=5)
    xs = [i[0] for i in items]
    line(f"M{xs[1]} {label_y + 10}V{bar_y}")
    line(f"M{xs[0]} {bar_y + 9}V{bar_y}H{xs[-1]}V{bar_y + 9}")
    line(f"M{xs[1]} {bar_y}v9")
    for ix, name, slug, c in items:
        if slug:
            logo(slug, ix, icon_y, c)
        text(ix, name_y, name)


# Tiêu đề
text(477, 343, "THE WEB APP STACK", 39, spacing=3)
text(476, 375, "Know the layers. Then pick the tools.", 20, "#d4d4d4", 400)
glow("#60a5fa", '<circle cx="409" cy="402" r="5"/><path d="M400 419v-2a9 8 0 0 1 18 0v2z"/>', 2.5)
text(491, 416, "User Request", 20, weight=400)
line("M476 428V438")
line("M238 442V438H715V442")

# Frontend / Backend
glow("#4ade80", '<circle cx="238" cy="468" r="20"/><ellipse cx="238" cy="468" rx="9" ry="20"/>'
     '<path d="M218 468h40"/>')
glow(PURPLE, '<rect x="695" y="449" width="40" height="17" rx="3"/>'
     '<rect x="695" y="471" width="40" height="17" rx="3"/><path d="M703 457.5h.1M703 479.5h.1"/>')
group(238, "FRONTEND", 517, GREEN, [
    (106, "React", "react", "#9feaf9"),
    (238, "Next.js", "nextdotjs", "#fff"),
    (370, "Vue", "vuedotjs", "#4fd08b"),
], 537, 571, 613)
group(715, "BACKEND", 517, PURPLE, [
    (582, "Node.js", "nodedotjs", "#7cc36a"),
    (715, "FastAPI", "fastapi", "#10c4a0"),
    (847, "Go", "go", "#22c3e0"),
], 537, 571, 613)

# Đường nối sang ba tầng giữa
line("M53 633H900")
line("M476 614V645M168 633v12M785 633v12")

# Auth / API / Services
glow("#4ade80", '<path d="M168 652l18 6v13q-1 14-18 21q-17-7-18-21v-13z"/>'
     '<path d="M160 672l6 6 11-12"/>', fill="#14532d")
glow("#60a5fa", '<path d="M470 653q-7 0-7 7v6q0 6-5 6q5 0 5 6v6q0 7 7 7'
     'M482 653q7 0 7 7v6q0 6 5 6q-5 0-5 6v6q0 7-7 7"/>')
glow("#facc15", '<path d="M778 654v10M792 654v10M773 665h24v5a12 11 0 0 1-24 0zM785 681v10"/>')
group(168, "AUTH", 720, GREEN, [
    (68, "Clerk", "clerk", "#7c5cff"),
    (168, "Auth0", "auth0", "#eb5424"),
    (267, "Supabase", "supabase", "#3ecf8e"),
], 740, 774, 816)
group(477, "API  LAYER", 720, BLUE, [
    (383, "REST", None, None),
    (476, "GraphQL", "graphql", "#e535ab"),
    (569, "tRPC", "trpc", "#8ec5ff"),
], 740, 774, 816)
glow("#fff", '<path d="M375 766l-9 9 9 9M392 766l9 9-9 9M388 762l-9 26"/>', 3)
group(786, "SERVICES", 720, YELLOW, [
    (685, "Stripe", "stripe", "#7b6cf6"),
    (785, "Resend", "resend", "#fff"),
    (885, "Algolia", "algolia", "#5468ff"),
], 740, 774, 816)

# Auth middleware và các đường đổ về tầng dữ liệu
add('<rect x="68" y="833" width="200" height="38" rx="6" fill="#06180c" '
    'stroke="#bbf7d0" stroke-width="2"/>')
glow("#4ade80", '<circle cx="94" cy="848" r="6"/><path d="M90 853l-9 9M84 859l4 4"/>', 2.5)
text(180, 858, "Auth Middleware")
line("M268 852H353V876", True)
line("M476 830V876", True)
line("M785 830V852H600V876", True)
for ax, ay in ((353, 888), (476, 888), (600, 888)):
    arrow(ax, ay)
line("M353 888L476 907L600 888M476 888V912")

# Data layer
glow(PURPLE, '<ellipse cx="476" cy="924" rx="19" ry="7"/>'
     '<path d="M457 924v26c0 4 9 7 19 7s19-3 19-7v-26M457 937c0 4 9 7 19 7s19-3 19-7"/>')
group(477, "DATA  LAYER", 986, PURPLE, [
    (291, "PostgreSQL", "postgresql", "#8fa8ee"),
    (476, "MySQL", "mysql", "#a9cbe0"),
    (661, "MongoDB", "mongodb", "#47a248"),
], 1005, 1040, 1081)

# Observability
glow("#fb923c", '<path d="M459 1104v35h36M469 1129v-9M478 1129v-22M487 1129v-15"/>')
group(477, "OBSERVABILITY", 1169, ORANGE, [
    (291, "Sentry", "sentry", "#b4a0e5"),
    (476, "Grafana", "grafana", "#f46800"),
    (661, "Datadog", "datadog", "#8b5fd0"),
], 1189, 1223, 1265)

# Deploy
glow("#4ade80", '<path d="M470 1308q10-20 27-22q-2 17-22 27zM470 1308l-10-1 7-12h11'
     'M475 1313l1 10 12-7v-11M459 1323q0-9 8-9q2 7-8 9z"/>', 3, "#14532d")
group(477, "DEPLOY", 1353, GREEN, [
    (291, "Vercel", "vercel", "#fff"),
    (476, "Railway", "railway", "#fff"),
    (661, "Cloudflare", "cloudflare", "#f38020"),
], 1372, 1406, 1448)

OUT.write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 280 953 1200" width="953" height="1200" '
    'font-family="Liberation Sans, Arial, Helvetica, sans-serif">\n'
    '<defs><filter id="glow" filterUnits="userSpaceOnUse" x="0" y="280" width="953" height="1200">'
    '<feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/>'
    '<feMergeNode in="SourceGraphic"/></feMerge></filter></defs>\n'
    '<rect x="0" y="280" width="953" height="1200" fill="#000"/>\n'
    + "\n".join(svg) + "\n</svg>\n"
)

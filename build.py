"""Builds the project video pages. Pages show the project title and video only."""
base = "https://olumideogunjebi.github.io/project-videos/"

# slug, title, poster, [(video file, caption or None)], extra html
pages = [
    ("exam-timetabling", "Exam Timetabling as a Constraint Satisfaction Problem", "exam-timetabling-csp",
     [("exam-timetabling-csp", None)], ""),
    ("mongoledger", "MongoLedger: Tamper Evidence for MongoDB", "mongoledger",
     [("mongoledger", None)], ""),
    ("mongoledger-proposal", "MongoLedger: Proposal Presentation", "mongoledger-proposal",
     [("mongoledger-proposal", None)], ""),
    ("currency-converter", "Real-Time Multi-Source Currency Converter", "currency-converter",
     [("currency-converter", None)], ""),
    ("security-check", "Email and Domain Security Check Website", "security-check",
     [("security-check-explainer", "How the check works"), ("security-check-advert", "Promo video")],
     '<p class="link">Live site: <a href="https://ogunjebicyber.com">ogunjebicyber.com</a></p>'),
    ("ftree26", "ftree26: Directory-Tree Utility in C", "ftree26",
     [("ftree26", "Presentation and demo"), ("ftree26-code-walkthrough", "Code walkthrough")], ""),
    ("prctree", "prctree: Linux Process-Tree Explorer in C", "prctree",
     [("prctree", None)], ""),
    ("minishell", "Minishell: A Unix Shell in C", "minishell",
     [("minishell", None)], ""),
    ("f26backup", "f26backup: Automated Backup Daemon in Bash", "f26backup",
     [("f26backup", None)], ""),
    ("eight-puzzle", "8-Puzzle Solver: Comparing Uninformed and Heuristic Search", "eight-puzzle",
     [("eight-puzzle", None)], ""),
]

css = """body{margin:0;font-family:Arial,Helvetica,sans-serif;background:#f4f6fa;color:#1a1a1a}
header{background:#1F3864;color:#fff;padding:20px 24px}header a{color:#cfe0ff;text-decoration:none;font-size:14px}
h1{margin:6px 0 0;font-size:24px}main{max-width:1000px;margin:24px auto;padding:0 16px}
video{width:100%;max-height:80vh;background:#000;border-radius:6px}h2.cap{font-size:16px;color:#1F3864;margin:22px 0 8px}
p.link{font-size:15px}p.link a{color:#1F3864}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:16px}
.card{display:block;background:#fff;border-radius:8px;padding:12px;text-decoration:none;color:inherit;box-shadow:0 1px 3px rgba(0,0,0,.12)}
.card img{width:100%;aspect-ratio:16/9;object-fit:cover;object-position:top;border-radius:4px}.card h2{font-size:16px;margin:10px 0 2px;color:#1F3864}
footer{max-width:1000px;margin:0 auto 32px;padding:0 16px;font-size:13px;color:#555}"""

foot = ('<footer>Olumide Ogunjebi · <a href="https://www.linkedin.com/in/olumide-ogunjebi-21675039/">LinkedIn</a>'
        '</footer></body></html>')


def head(title, img, url):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Olumide Ogunjebi</title><meta name="description" content="{title}">
<meta property="og:type" content="video.other"><meta property="og:title" content="{title}"><meta property="og:description" content="{title}">
<meta property="og:image" content="{base}{img}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image">
<style>{css}</style></head><body>"""


cards = ""
for slug, title, poster, videos, extra in pages:
    body = ""
    for i, (v, cap) in enumerate(videos):
        if cap:
            body += f'<h2 class="cap">{cap}</h2>'
        p = f' poster="img/{poster}.jpg"' if i == 0 else ""
        body += (f'<video controls preload="metadata"{p}><source src="videos/{v}.mp4" type="video/mp4">'
                 f'Your browser cannot play this video. <a href="videos/{v}.mp4">Download it</a>.</video>\n')
    html = (head(title, f"img/{poster}.jpg", f"{base}{slug}.html")
            + f'<header><a href="./">← All project videos</a><h1>{title}</h1></header><main>\n{body}{extra}</main>' + foot)
    open(f"{slug}.html", "w").write(html)
    cards += f'<a class="card" href="{slug}.html"><img src="img/{poster}.jpg" alt="{title}"><h2>{title}</h2></a>\n'

open("index.html", "w").write(head("Project presentation videos", "img/exam-timetabling-csp.jpg", base)
                              + f'<header><h1>Project presentation videos</h1></header><main><div class="grid">\n{cards}</div></main>' + foot)

open("README.md", "w").write(
    "# Project presentation videos\n\nPresentation and demo videos by Olumide Ogunjebi, published at " + base + "\n\n"
    + "".join(f"- [{t}]({base}{s}.html)\n" for s, t, *_ in pages))

"""Build the public site from the source page.

Usage: python3 tools/build.py SOURCE_INDEX_HTML [YYYY-MM-DD]
Writes index.html (English metadata), ko/index.html (Korean), sitemap.xml and robots.txt.
"""
import datetime, html, json, pathlib, re, sys

SITE = "https://knut-racing-team.github.io/"
VERIFY = "m6OcOnyJThmkgV9ENe-aINisgxuK2kFl-8VuSuWg9Gw"  # Google Search Console "HTML tag" content value
ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = {
    "en": ("", "KNUT Racing",
           "KNUT Racing is the student Formula team of Korea National University of Transportation (KNUT), building the XEF-01 electric race car for the 2027 KSAE Formula season.",
           "en_US"),
    "ko": ("ko/", "KNUT Racing",
           "한국교통대학교 자동차공학과 학생 포뮬러 팀 KNUT Racing입니다. 2027 KSAE 대회 E-Formula 부문에 출전할 전기 포뮬러 차량 XEF-01을 직접 설계하고 제작합니다.",
           "ko_KR"),
}


def head(lang):
    path, title, desc, locale = PAGES[lang]
    e = lambda s: html.escape(s, quote=True)
    up = "../" if path else ""
    org = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": "KNUT Racing", "alternateName": ["KNUT Racing Team", "한국교통대학교 KNUT Racing"], "url": SITE},
        {"@type": "Organization", "name": "KNUT Racing", "url": SITE, "logo": SITE + "favicon.png",
         "description": desc, "email": "knut.formula0429@gmail.com",
         "sameAs": ["https://www.instagram.com/knut_racing_/"],
         "parentOrganization": {"@type": "CollegeOrUniversity", "name": "Korea National University of Transportation", "alternateName": "한국교통대학교"}}]}
    out = [f"<title>{e(title)}</title>",
           f'<meta name="description" content="{e(desc)}">',
           f'<link rel="canonical" href="{SITE}{path}">']
    out += [f'<link rel="alternate" hreflang="{l}" href="{SITE}{p[0]}">' for l, p in PAGES.items()]
    out += [f'<link rel="alternate" hreflang="x-default" href="{SITE}">',
            f'<link rel="icon" type="image/png" sizes="192x192" href="{up}favicon.png">',
            f'<link rel="icon" type="image/svg+xml" href="{up}favicon.svg">',
            '<meta property="og:type" content="website">', '<meta property="og:site_name" content="KNUT Racing">',
            f'<meta property="og:title" content="{e(title)}">', f'<meta property="og:description" content="{e(desc)}">',
            f'<meta property="og:url" content="{SITE}{path}">', f'<meta property="og:image" content="{SITE}img/team2026.jpg">',
            f'<meta property="og:locale" content="{locale}">', '<meta name="twitter:card" content="summary_large_image">']
    if VERIFY:
        out.append(f'<meta name="google-site-verification" content="{e(VERIFY)}">')
    out.append('<script type="application/ld+json">' + json.dumps(org, ensure_ascii=False) + "</script>")
    return "\n".join(out)


def swap(s, old, new):
    assert s.count(old) == 1, (old, s.count(old))
    return s.replace(old, new)


src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
day = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().isoformat()
title = re.search(r"<title>.*?</title>", src).group(0)
(ROOT / "index.html").write_text(swap(src, title, head("en")), encoding="utf-8")

ko = swap(src, title, head("ko"))
ko = swap(ko, '<html lang="en">', '<html lang="ko">')
ko = re.sub(r'(src|href)="img/', r'\1="../img/', ko)
ko = swap(ko, "try{l=new URLSearchParams(location.search).get('lang')}catch(e){}", "l='ko';")
(ROOT / "ko").mkdir(exist_ok=True)
(ROOT / "ko/index.html").write_text(ko, encoding="utf-8")

urls = "".join(f"  <url><loc>{SITE}{p[0]}</loc><lastmod>{day}</lastmod></url>\n" for p in PAGES.values())
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")

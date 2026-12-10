"""
Single source of truth for the CV.
Generates:  assets/cv/mostafa_karam_saeed_cv.docx  (ATS-friendly, single column)
            the HTML preview inside index.html (between CV-BODY markers)
PDF is produced from the DOCX with docx2pdf (needs MS Word):  python generate_cv_docx.py --pdf
"""
import html
import os
import re
import sys

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = os.path.dirname(os.path.abspath(__file__))
DOCX_OUT = os.path.join(ROOT, "assets", "cv", "mostafa_karam_saeed_cv.docx")
PDF_OUT = os.path.join(ROOT, "assets", "cv", "mostafa_karam_saeed_cv.pdf")
INDEX = os.path.join(ROOT, "index.html")

FONT = "Calibri"
W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'

# --------------------------------------------------------------------------
# CONTENT
# --------------------------------------------------------------------------
NAME = "Mostafa Karam Saeed"
HEADLINE = "Mobile Developer | Flutter & Dart | Android & iOS Applications"
LOCATION = "Giza, Egypt"
PHONE = "+20 111 331 2766"
EMAIL = "mostafakaram345678@gmail.com"
GITHUB = ("github.com/Mostafakaram55", "https://github.com/Mostafakaram55")
LINKEDIN = ("linkedin.com/in/mostafa-karam-21abbb244", "https://www.linkedin.com/in/mostafa-karam-21abbb244")

SUMMARY = (
    "Mobile Developer specializing in Flutter and Dart, with 2+ years of professional experience at MDSoft "
    "building and maintaining production-ready Android and iOS applications and web dashboards. Experienced in "
    "Clean Architecture, MVVM, Bloc/Cubit state management, REST API integration, Firebase, and CI/CD. "
    "Delivered 5 live production projects, including apps published on Google Play and the Apple App Store."
)

SKILLS = [
    ("Languages", "Dart, Python, C#, C++, SQL"),
    ("Mobile Development", "Flutter, Android, iOS, Cross-Platform Development, Mobile Applications, Mobile App Development, UI Implementation, REST APIs, WebSockets, Google Maps SDK, Push Notifications (FCM)"),
    ("State Management", "Bloc, Cubit, Provider"),
    ("Architecture & Patterns", "Clean Architecture, MVVM, Repository Pattern, Dependency Injection (GetIt, Injectable)"),
    ("Backend & Cloud", "Firebase (Authentication, Firestore, Cloud Messaging), API Integration"),
    ("DevOps & Release", "CI/CD, GitHub Actions, Version Automation, Gradle and Info.plist build configuration, Google Play and App Store deployment"),
    ("Tools", "Git, GitHub, VS Code, Android Studio, Firebase Console, Postman"),
    ("Hardware & Networking", "Arduino, networking fundamentals"),
    ("Soft Skills", "Teamwork, Communication, Interpersonal Skills, Multitasking, Problem Solving, Continuous Learning"),
]

EXPERIENCE = [
    ("Flutter Developer", "MDSoft", "Sep 2024 - Present", [
        "Build and maintain production Flutter apps for Android and iOS, released on Google Play and the Apple App Store.",
        "Built KORLEN, a full-featured e-commerce app, plus two white-label clones (HTG and Veron) that share one codebase with custom branding and configuration.",
        "Built Tok Tok Taxi, a delivery and ride-hailing platform made of 3 mobile apps (user, driver, agent) and an admin dashboard, with live location tracking and Bluetooth receipt printing.",
        "Built Gb Ghadir, an e-commerce app with WhatsApp chat and a custom WebSocket live chat for real-time technical support.",
        "Built VA Note, a patient management and appointment app using Firebase Firestore, FCM reminders, and MVVM Clean Architecture.",
        "Built Vitamin, a restaurant ordering app with an admin dashboard, integrated with a third-party delivery service and the QCard payment gateway.",
        "Configured GitHub Actions CI/CD pipelines for automated APK/AAB builds and deployments.",
    ]),
    ("Flutter Intern", "Instant Software Solutions", "2022", [
        "Implemented Flutter features and UI screens from design specifications.",
        "Integrated REST APIs and handled loading, error, and empty states.",
        "Applied Bloc/Cubit state management and Clean Architecture principles.",
        "Worked with Firebase services and collaborated with the team through Git.",
        "Received a Certificate of Appreciation for completing the 3-month Flutter Developer training.",
    ]),
]

# (title, [(label, url)], [bullets])
PROJECTS = [
    ("KORLEN - E-Commerce App (with HTG & Veron clones)", [
        ("Play Store", "https://play.google.com/store/apps/details?id=com.mdsoft.korlen&hl=en"),
        ("App Store", "https://apps.apple.com/eg/app/%D9%83%D9%88%D8%B1%D9%84%D9%86/id6758906505"),
        ("Admin Dashboard", "https://korlen-test.md-soft.app/"),
    ], [
        "Built an online retail app with product catalog, cart, and secure checkout.",
        "Delivered two white-label clones (HTG and Veron) by reusing the core codebase with custom branding and store configuration.",
        "Implemented real-time order updates and push notifications with Firebase Cloud Messaging.",
    ]),
    ("Tok Tok Taxi - Delivery & Ride-Hailing Platform", [
        ("User App (Android)", "https://play.google.com/store/apps/details?id=com.mdsoft.tok_tok_taxi_user&hl=ar"),
        ("User App (iOS)", "https://apps.apple.com/om/app/%D8%AA-%D9%83-%D8%AA-%D9%83-%D8%AA%D9%83%D8%B3%D9%8A/id6749179422"),
        ("Driver App (Android)", "https://play.google.com/store/apps/details?id=com.mdsoft.tok_tok_taxi_drivers"),
        ("Driver App (iOS)", "https://apps.apple.com/om/app/id6749203906"),
        ("Agent App (Android)", "https://play.google.com/store/apps/details?id=com.mdsoft.tok_tok_taxi_agent"),
        ("Agent App (iOS)", "https://apps.apple.com/om/app/%D8%AA-%D9%83-%D8%AA-%D9%83-%D8%A7%D9%84%D9%88%D9%83%D9%8A%D9%84/id6749199890"),
        ("Dashboard", "https://new-toktok-test.md-soft.app/"),
    ], [
        "Built a delivery and ride-hailing ecosystem with live trip tracking through Google Maps.",
        "Developed separate customer, driver, and agent apps plus an admin dashboard to manage operations.",
        "Implemented Bluetooth receipt printing and internal printing workflows for order fulfillment.",
    ]),
    ("Gb Ghadir - E-Commerce App with Live Chat Support", [
        ("Play Store", "https://play.google.com/store/apps/details?id=com.mdsoft.gbghadir&hl=en"),
    ], [
        "Built an e-commerce app covering catalog browsing, cart, and checkout.",
        "Integrated real-time support through WhatsApp chat and a custom in-app live chat built with WebSockets.",
    ]),
    ("VA Note - Patient Management & Appointment App", [
        ("Play Store", "https://play.google.com/store/apps/details?id=com.mdsoft.vanotesclinic"),
        ("App Store", "https://apps.apple.com/us/app/va-note/id6759074915"),
        ("Dashboard", "https://www.va-note.com/clinic/"),
    ], [
        "Built a clinic app for organized scheduling and visit tracking.",
        "Stored patient information, health details, and per-visit doctor notes in Firebase Firestore.",
        "Sent FCM push notifications to remind patients of upcoming appointments.",
        "Managed state with Bloc/Cubit under MVVM and Clean Architecture.",
    ]),
    ("Vitamin - Restaurant Order Management App", [
        ("Play Store", "https://play.google.com/store/apps/details?id=com.mdSoft.vitamin&pcampaignid=web_share"),
        ("App Store", "https://apps.apple.com/us/app/vitamin/id6802745158?l=ar"),
        ("Admin Dashboard", "https://vitamin.md-iraqsoft.com/"),
    ], [
        "Built the customer app for browsing the menu and placing orders.",
        "Built the admin dashboard to manage orders, categories, products, and sub-products.",
        "Integrated a third-party delivery service (Speedo) to hand off confirmed orders.",
        "Integrated the QCard payment gateway for in-app payments.",
    ]),
]

EDUCATION = [("Bachelor of Science in Computer Science", "Tiba Academy for Science and Technology", "2023")]

CERTIFICATIONS = [
    ("Flutter, Advanced Flutter, and Networks (30 hours each)", "MASA for Training & Consulting", "Jul 2022 - Sep 2022"),
    ("Arduino (Project Maker), grade: Excellent", "4G Academy", "Feb 2021"),
    ("Python & AI with Android Mobile Application", "TSA - Progress and Knowledge for Educational Services", "Oct 2020 - Nov 2020"),
]


# --------------------------------------------------------------------------
# DOCX
# --------------------------------------------------------------------------
def style_run(run, size=10.5, bold=False, italic=False, color=None):
    run.font.name = FONT
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)


def add_link(par, url, text, size=10.5):
    r_id = par.part.relate_to(url, docx.opc.constants.RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    link = parse_xml(f'<w:hyperlink {W} xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" r:id="{r_id}"/>')
    run = parse_xml(
        f'<w:r {W}><w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}"/><w:color w:val="1F4E9E"/>'
        f'<w:sz w:val="{int(size * 2)}"/><w:u w:val="single"/></w:rPr>'
        f'<w:t xml:space="preserve">{html.escape(text)}</w:t></w:r>'
    )
    link.append(run)
    par._p.append(link)


def para(doc, before=0, after=0, align=None, keep=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.08
    if align:
        p.alignment = align
    if keep:
        p.paragraph_format.keep_with_next = True
    return p


def section(doc, title):
    p = para(doc, before=9, after=3, keep=True)
    p._p.get_or_add_pPr().append(parse_xml(
        f'<w:pBdr {W}><w:bottom w:val="single" w:sz="6" w:space="1" w:color="333333"/></w:pBdr>'))
    style_run(p.add_run(title), size=11.5, bold=True)


def entry(doc, left_bold, left_rest, right):
    p = para(doc, before=5, after=1.5, keep=True)
    p._p.get_or_add_pPr().append(parse_xml(f'<w:tabs {W}><w:tab w:val="right" w:pos="10800"/></w:tabs>'))
    style_run(p.add_run(left_bold), bold=True)
    if left_rest:
        style_run(p.add_run(" | " + left_rest))
    style_run(p.add_run("\t"))
    style_run(p.add_run(right), size=10, italic=True, color=(70, 70, 70))


def bullet(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.first_line_indent = Inches(-0.18)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1.5)
    p.paragraph_format.line_spacing = 1.08
    style_run(p.add_run("\u2022  " + text))


def build_docx():
    doc = docx.Document()
    sec = doc.sections[0]
    sec.top_margin = sec.bottom_margin = Inches(0.55)
    sec.left_margin = sec.right_margin = Inches(0.5)
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    st.font.size = Pt(10.5)
    doc.core_properties.title = f"{NAME} - CV"
    doc.core_properties.author = NAME

    p = para(doc, after=1, align=WD_ALIGN_PARAGRAPH.CENTER)
    style_run(p.add_run(NAME), size=20, bold=True)
    p = para(doc, after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    style_run(p.add_run(HEADLINE), size=11, bold=True, color=(31, 78, 158))
    p = para(doc, after=1, align=WD_ALIGN_PARAGRAPH.CENTER)
    style_run(p.add_run(f"{LOCATION} | {PHONE} | "))
    add_link(p, "mailto:" + EMAIL, EMAIL)
    p = para(doc, after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_link(p, GITHUB[1], GITHUB[0])
    style_run(p.add_run(" | "))
    add_link(p, LINKEDIN[1], LINKEDIN[0])

    section(doc, "PROFESSIONAL SUMMARY")
    style_run(para(doc, after=2).add_run(SUMMARY))

    section(doc, "TECHNICAL SKILLS")
    for label, val in SKILLS:
        p = para(doc, after=1)
        style_run(p.add_run(label + ": "), bold=True)
        style_run(p.add_run(val))

    section(doc, "PROFESSIONAL EXPERIENCE")
    for title, company, dates, bullets in EXPERIENCE:
        entry(doc, title, company, dates)
        for b in bullets:
            bullet(doc, b)

    section(doc, "PROJECTS")
    for title, links, bullets in PROJECTS:
        p = para(doc, before=5, after=0.5, keep=True)
        style_run(p.add_run(title), bold=True)
        p = para(doc, after=1.5, keep=True)
        for i, (label, url) in enumerate(links):
            if i:
                style_run(p.add_run(" | "), size=10)
            add_link(p, url, label, size=10)
        for b in bullets:
            bullet(doc, b)

    section(doc, "EDUCATION")
    for deg, school, when in EDUCATION:
        entry(doc, deg, school, when)

    section(doc, "CERTIFICATIONS & TRAINING")
    for name, issuer, when in CERTIFICATIONS:
        entry(doc, name, issuer, when)

    os.makedirs(os.path.dirname(DOCX_OUT), exist_ok=True)
    doc.save(DOCX_OUT)
    print("DOCX:", DOCX_OUT)


# --------------------------------------------------------------------------
# HTML preview (spliced into index.html)
# --------------------------------------------------------------------------
def e(s):
    return html.escape(s, quote=False)


def build_html():
    def row(left, right, first=False):
        return (f'<div class="cv-row{" cv-row-first" if first else ""}"><span class="cv-row-title">{left}</span>'
                f'<span class="cv-row-date">{e(right)}</span></div>')

    def ul(items):
        return "<ul class=\"cv-list\">" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

    out = [
        '<div class="cv-header">',
        f"  <h2>{e(NAME)}</h2>",
        f'  <div class="cv-headline">{e(HEADLINE)}</div>',
        f'  <div class="cv-contact">{e(LOCATION)} | {e(PHONE)} | <a href="mailto:{EMAIL}">{EMAIL}</a></div>',
        f'  <div class="cv-contact"><a href="{GITHUB[1]}" target="_blank" rel="noopener">{GITHUB[0]}</a> | '
        f'<a href="{LINKEDIN[1]}" target="_blank" rel="noopener">{LINKEDIN[0]}</a></div>',
        "</div>",
        '<div class="cv-section-h">Professional Summary</div>',
        f"<p>{e(SUMMARY)}</p>",
        '<div class="cv-section-h">Technical Skills</div>',
        '<ul class="cv-list">' + "".join(f"<li><strong>{e(l)}:</strong> {e(v)}</li>" for l, v in SKILLS) + "</ul>",
        '<div class="cv-section-h">Professional Experience</div>',
    ]
    for title, company, dates, bullets in EXPERIENCE:
        out.append(row(f"{e(title)} | {e(company)}", dates))
        out.append(ul(bullets))
    out.append('<div class="cv-section-h">Projects</div>')
    for title, links, bullets in PROJECTS:
        out.append(f'<div class="cv-row"><span class="cv-row-title">{e(title)}</span></div>')
        out.append('<div class="cv-links">' + " | ".join(
            f'<a href="{html.escape(u)}" target="_blank" rel="noopener">{e(l)}</a>' for l, u in links) + "</div>")
        out.append(ul(bullets))
    out.append('<div class="cv-section-h">Education</div>')
    for deg, school, when in EDUCATION:
        out.append(row(f"{e(deg)} | {e(school)}", when))
    out.append('<div class="cv-section-h">Certifications &amp; Training</div>')
    for name, issuer, when in CERTIFICATIONS:
        out.append(row(f"{e(name)} | {e(issuer)}", when))
    return "\n        ".join(out)


def splice_html():
    with open(INDEX, encoding="utf-8") as f:
        src = f.read()
    body = build_html()
    block = f'<!--CV-BODY-START-->\n        {body}\n        <!--CV-BODY-END-->'
    if "<!--CV-BODY-START-->" in src:
        src = re.sub(r"<!--CV-BODY-START-->.*?<!--CV-BODY-END-->", lambda m: block, src, flags=re.S)
    else:
        m = re.search(r'(<div class="cv-preview-body">)(.*?)(\n      </div>\n    </div>\n  </div>\n\n  <!-- Back to Top)', src, flags=re.S)
        assert m, "cv-preview-body not found"
        src = src[:m.start(2)] + "\n        " + block + src[m.end(2):]
    with open(INDEX, "w", encoding="utf-8", newline="") as f:
        f.write(src)
    print("HTML preview updated")


if __name__ == "__main__":
    build_docx()
    splice_html()
    if "--pdf" in sys.argv:
        from docx2pdf import convert
        convert(DOCX_OUT, PDF_OUT)
        print("PDF:", PDF_OUT)

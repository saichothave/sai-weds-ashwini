"""Generate invitation variants from index.html (groom-first, English).

Run from the repo root:  python tools/build_variants.py
Outputs:
  bride-first/index.html  - Ashwini & Sai, bride details shown first
  marathi/index.html      - Marathi text (groom first)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = (ROOT / "index.html").read_text(encoding="utf-8")


def sub(html, old, new, count=None):
    n = html.count(old)
    if n == 0 or (count is not None and n != count):
        raise SystemExit(f"Expected {count or '>=1'} of {old!r}, found {n}")
    return html.replace(old, new)


def to_subfolder(html):
    for attr in ('href="css/', 'src="js/', 'src="images/', 'content="images/'):
        html = sub(html, attr, attr.replace('="', '="../'))
    return html


def swap_blocks(html, pattern_a, pattern_b):
    a = re.search(pattern_a, html, re.S)
    b = re.search(pattern_b, html, re.S)
    if not a or not b:
        raise SystemExit("block not found")
    first, second = sorted([a, b], key=lambda m: m.start())
    return (html[:first.start()] + second.group(0) + html[first.end():second.start()]
            + first.group(0) + html[second.end():])


def swap_sides(block):
    return block.replace("from-left", "@@L").replace("from-right", "from-left").replace("@@L", "from-right")


def bride_first(html):
    html = to_subfolder(html)
    html = sub(html, "Sai<span>&amp;</span>Ashwini", "Ashwini<span>&amp;</span>Sai", 1)
    html = sub(html, "Sai <span>&amp;</span> Ashwini", "Ashwini <span>&amp;</span> Sai", 1)
    html = sub(html, "Sai &amp; Ashwini", "Ashwini &amp; Sai")
    html = sub(html, "Sai and Ashwini", "Ashwini and Sai")
    html = sub(html, "The Groom &amp; The Bride", "The Bride &amp; The Groom", 1)
    groom = r'<div class="person reveal from-left">.*?#ChotaBeta.*?</div>\s*</div>'
    bride = r'<div class="person reveal from-right">.*?#BadiBeti.*?</div>\s*</div>'
    html = swap_blocks(html, groom, bride)
    groom_f = r'<div class="family-card reveal from-left">.*?</div>'
    bride_f = r'<div class="family-card reveal from-right">.*?</div>'
    html = swap_blocks(html, groom_f, bride_f)
    # mirror slide-in directions so the first card still enters from the left
    start = html.index('<div class="couple-grid">')
    end = html.index('<div class="together')
    html = html[:start] + swap_sides(html[start:end]) + html[end:]
    start = html.index('<div class="family-grid">')
    end = html.index('</section>', start)
    html = html[:start] + swap_sides(html[start:end]) + html[end:]
    return html


MR = [
    ('<html lang="en">', '<html lang="mr">'),
    ("<title>Sai &amp; Ashwini – Wedding Invitation</title>", "<title>साई &amp; अश्विनी – शुभविवाह निमंत्रण</title>"),
    ('content="Join us to celebrate the wedding of Sai &amp; Ashwini on 11th February 2027 at Sai Vitthala Lawns, Shirdi."',
     'content="साई आणि अश्विनी यांच्या शुभविवाहास ११ फेब्रुवारी २०२७ रोजी साई विठ्ठला लॉन्स, शिर्डी येथे आपण अवश्य यावे."'),
    ('content="Sai &amp; Ashwini – Wedding Invitation"', 'content="साई &amp; अश्विनी – शुभविवाह निमंत्रण"'),
    ('content="11th February 2027 • Sai Vitthala Lawns, Shirdi"', 'content="११ फेब्रुवारी २०२७ • साई विठ्ठला लॉन्स, शिर्डी"'),
    ("family=Jost:wght@300;400;500", "family=Jost:wght@300;400;500&family=Kalam:wght@400;700&family=Mukta:wght@300;400;600&family=Tiro+Devanagari+Marathi:ital@0;1"),
    ('<p class="eyebrow">You\'re Invited</p>', '<p class="eyebrow">सस्नेह निमंत्रण</p>'),
    ("Sai<span>&amp;</span>Ashwini", "साई<span>&amp;</span>अश्विनी"),
    ('aria-label="Open invitation"', 'aria-label="निमंत्रण उघडा"'),
    ("<span>Tap to Open</span>", "<span>उघडा</span>"),
    ('aria-label="Play or pause music" title="Play / Pause music"', 'aria-label="संगीत सुरू / बंद" title="संगीत सुरू / बंद"'),
    ('<p class="eyebrow reveal">The Wedding Of</p>', '<p class="eyebrow reveal">॥ शुभविवाह ॥</p>'),
    ("Sai <span>&amp;</span> Ashwini", "साई <span>&amp;</span> अश्विनी"),
    ('alt="Illustration of Sai and Ashwini as bride and groom"', 'alt="वर-वधू साई आणि अश्विनी"'),
    ("Scroll to Explore", "पुढे पाहा"),
    ('<p class="eyebrow reveal">Meet the Couple</p>', '<p class="eyebrow reveal">वधू-वर परिचय</p>'),
    ("The Groom &amp; The Bride", "वर आणि वधू"),
    ("Two families, two hearts and one beautiful beginning — we can't wait to celebrate with you.",
     "दोन कुटुंबे, दोन मने आणि एका सुंदर प्रवासाची सुरुवात — आपल्या उपस्थितीची आम्ही आतुरतेने वाट पाहत आहोत."),
    ('alt="Sai"', 'alt="साई"'),
    ('<p class="role">The Groom</p>', '<p class="role">वर</p>'),
    ('<h3 class="script person-name">Sai</h3>', '<h3 class="script person-name">चि. साई</h3>'),
    ("Son of Sunil &amp; Chhaya Chothave 💛<br />Ghar ka pyara #ChotaBeta 💛",
     "सौ. छाया व श्री. सुनील चोथवे यांचे सुपुत्र 💛<br />घरचा लाडका #धाकटा_लेक 💛"),
    ('alt="Ashwini"', 'alt="अश्विनी"'),
    ('<p class="role">The Bride</p>', '<p class="role">वधू</p>'),
    ('<h3 class="script person-name">Ashwini</h3>', '<h3 class="script person-name">चि. सौ. कां. अश्विनी</h3>'),
    ("Daughter of Ashok &amp; Vidya Kote ❤️<br />Ghar ki laadli #BadiBeti ❤️",
     "सौ. विद्या व श्री. अशोक कोटे यांची ज्येष्ठ कन्या ❤️<br />घरची लाडकी #मोठी_लेक ❤️"),
    ('alt="Sai and Ashwini together"', 'alt="साई आणि अश्विनी"'),
    ("Two Hearts • One Journey • Forever Together", "दोन मने • एक प्रवास • सदैव सोबत"),
    ('<p class="eyebrow reveal">Celebrations</p>', '<p class="eyebrow reveal">मंगल सोहळे</p>'),
    ("Wedding Functions", "विवाह कार्यक्रम"),
    ("A celebration of love, colours and blessings.", "प्रेम, रंग आणि आशीर्वादांचा उत्सव."),
    ('alt="Engagement illustration"', 'alt="साखरपुडा"'),
    ("<h3>Engagement</h3>", "<h3>साखरपुडा</h3>"),
    ("The exchange of rings and promises, blessed by our families.",
     "कुटुंबियांच्या आशीर्वादाने अंगठ्या आणि वचनांची देवाणघेवाण."),
    ("📅 10th February 2027", "📅 बुधवार, १० फेब्रुवारी २०२७"),
    ("🕔 5:00 PM", "🕔 सायं. ५:०० वा."),
    ("📍 Sai Vitthala Lawns, Shirdi, MH", "📍 साई विठ्ठला लॉन्स, शिर्डी"),
    ('alt="Haldi illustration"', 'alt="हळद"'),
    ("<h3>Haldi</h3>", "<h3>हळद</h3>"),
    ("A celebration of turmeric, laughter, and blessings from our loved ones.",
     "हळद, हास्य आणि प्रियजनांच्या आशीर्वादांचा आनंदसोहळा."),
    ("🕢 7:30 PM", "🕢 सायं. ७:३० वा."),
    ('alt="Wedding illustration"', 'alt="शुभविवाह"'),
    ("<h3>Wedding</h3>", "<h3>शुभविवाह</h3>"),
    ("The moment we take our vows, surrounded by everyone we love.",
     "आपल्या सर्व प्रियजनांच्या साक्षीने सप्तपदीचा मंगल क्षण."),
    ("📅 11th February 2027", "📅 गुरुवार, ११ फेब्रुवारी २०२७"),
    ("🕧 12:30 PM", "🕧 दु. १२:३० वा."),
    ("Get Directions", "मार्ग पाहा"),
    ('<p class="eyebrow reveal">A Little Surprise</p>', '<p class="eyebrow reveal">एक छोटंसं सरप्राइज</p>'),
    ("Save The Date", "तारीख लक्षात ठेवा"),
    ("Scratch the golden card below to uncover the day our forever begins.",
     "आमच्या नव्या आयुष्याची सुरुवात कोणत्या दिवशी होते ते पाहण्यासाठी खालील सोनेरी कार्ड घासा."),
    ('<p class="eyebrow light">Save the Date</p>', '<p class="eyebrow light">तारीख राखून ठेवा</p>'),
    ('<p class="scratch-date">11th February 2027</p>', '<p class="scratch-date">११ फेब्रुवारी २०२७</p>'),
    ('<canvas id="scratchCanvas"></canvas>', '<canvas id="scratchCanvas" data-label="✦ येथे घासा ✦"></canvas>'),
    ("Swipe across the card ✨", "कार्डवर बोट फिरवा ✨"),
    ('<p class="eyebrow light reveal">Counting Down</p>', '<p class="eyebrow light reveal">उलटी गणती</p>'),
    ("Until We Say “I Do”", "शुभमंगल सावधान"),
    ("<small>Days</small>", "<small>दिवस</small>"),
    ("<small>Hours</small>", "<small>तास</small>"),
    ("<small>Minutes</small>", "<small>मिनिटे</small>"),
    ("<small>Seconds</small>", "<small>सेकंद</small>"),
    ("11th February 2027 • 12:30 PM", "११ फेब्रुवारी २०२७ • दु. १२:३० वा."),
    ('<p class="eyebrow reveal">With Blessings From</p>', '<p class="eyebrow reveal">शुभाशीर्वाद</p>'),
    ("Our Families", "आमची कुटुंबे"),
    ("Two families joining hands with love and gratitude.", "प्रेम आणि कृतज्ञतेने एकत्र येणारी दोन कुटुंबे."),
    ("Groom's Family", "वरपक्ष"),
    ("<h3>Chothave Family</h3>", "<h3>चोथवे परिवार</h3>"),
    ("Bride's Family", "वधूपक्ष"),
    ("<h3>Kote Family</h3>", "<h3>कोटे परिवार</h3>"),
    ('<p class="eyebrow reveal">Find Us</p>', '<p class="eyebrow reveal">पत्ता</p>'),
    ("The Venue", "विवाहस्थळ"),
    ("Venue for All Functions", "सर्व कार्यक्रमांचे स्थळ"),
    ('title="Sai Vitthala Lawns map"', 'title="साई विठ्ठला लॉन्स नकाशा"'),
    ("Near Sai Teerth Theme Park, Shirdi, Maharashtra", "साई तीर्थ थीम पार्क जवळ, शिर्डी, महाराष्ट्र"),
    ("Engagement &amp; Haldi – 10th Feb 2027 &nbsp;|&nbsp; Wedding – 11th Feb 2027, 12:30 PM",
     "साखरपुडा व हळद – १० फेब्रुवारी २०२७ &nbsp;|&nbsp; शुभविवाह – ११ फेब्रुवारी २०२७, दु. १२:३० वा."),
    ("Open Google Maps", "गूगल मॅप्स उघडा"),
    ("“Two souls, one heart, one beautiful journey.”", "“दोन जीव, एक मन, एक सुंदर प्रवास.”"),
    ("Made with <span class=\"beat inline\">❤</span> for Sai &amp; Ashwini",
     "साई &amp; अश्विनीसाठी <span class=\"beat inline\">❤</span> प्रेमाने"),
    ("Sai &amp; Ashwini", "साई &amp; अश्विनी"),
    ("11th February 2027", "११ फेब्रुवारी २०२७"),
    ("Sai Vitthala Lawns, Shirdi", "साई विठ्ठला लॉन्स, शिर्डी"),
]


def marathi(html):
    html = to_subfolder(html)
    for old, new in MR:
        html = sub(html, old, new)
    leftover = [w for w in ("Sai", "Ashwini", "February", "PM") if re.search(rf">[^<]*\b{w}\b[^<]*<", html)]
    if leftover:
        raise SystemExit(f"Untranslated text remains: {leftover}")
    return html


for folder, build in (("bride-first", bride_first), ("marathi", marathi)):
    out = ROOT / folder / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(build(BASE), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))

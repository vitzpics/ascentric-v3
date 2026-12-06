"""Check the Sunlit review draft and its commercial boundaries."""
from pathlib import Path
from html.parser import HTMLParser
import re

ROOT = Path(__file__).resolve().parents[1]
home = (ROOT / 'index.html').read_text()
work = (ROOT / 'services.html').read_text()
approach = (ROOT / 'approach.html').read_text()
summit = (ROOT / 'summit-session.html').read_text()
coaching = (ROOT / 'executive-coaching.html').read_text()

assert 'class="sun-coaching-feature"' in home
assert 'class="sun-team-paths"' in home
practice = home.split('class="sun-practice-layout"', 1)[1].split('Featured Summit Session', 1)[0]
paths = re.findall(r'href="([^"]+)"', practice)
assert paths == ['executive-coaching.html', 'services.html#team-development', 'services.html#culture', 'offsites.html'], paths
assert 'data-visible-desktop="3"' in home and home.count('class="testimonial-slide sun-quote"') == 5
assert 'data-carousel-prev' in home and 'data-carousel-next' in home and 'aria-live="polite"' in home
assert home.count('<section') == 7
assert 'The art of leadership begins with curiosity.' in home
assert home.index('class="sun-paths"') < home.index('Featured Summit Session')
assert work.index('id="coaching"') < work.index('id="team-development"') < work.index('id="culture"')
for anchor in ['build-culture', 'cultivate-culture', 'change-culture', 'repair-culture']:
    assert work.count('id="' + anchor + '"') == 1, anchor
assert 'gap-figure' not in home + approach
assert 'gap-plot' not in home + approach
assert 'three months, with six individual sessions' in work
assert 'The three-month coaching partnership' in coaching
assert 'Assessment and advisory support' in work
for label in ['Culture Design', 'Culture Cultivation', 'Culture Transformation']:
    assert '<h3>' + label + '</h3>' in home and '<h3>' + label + '</h3>' in work
assert 'No ongoing engagement required.' in home and 'No ongoing engagement required.' in work
assert 'Coaching arrangements &amp; confidentiality' in coaching
assert 'Personal coaching conversations remain confidential.' in approach
assert set(re.findall(r'\$\d+(?:,\d{3})*', home + work + summit + coaching)) == {'$500'}
assert '$500 · 90 minutes · Virtual' in summit
assert 'Request a Summit Session' in summit and 'Book a Summit Session' not in summit
assert 'interest=summit-session#contact-form' in summit
assert 'Sending a request does not book or charge you.' in summit
assert '<strong>Amy Rader</strong><span>Colleague</span>' in home
for private_detail in ['FitLot', 'Plan Bs', 'Plan A', 'deprioritizing a side project', 'refocusing his energy', 'redirecting energy']:
    assert private_detail not in home + summit, private_detail
assert 'sun-story-photo sun-story-photo--portrait' in home
assert 'What does EQ-i 2.0 help us understand?' in coaching
assert '<section id="eq-i">' in coaching and 'interest=eq-i#contact-form' in coaching
assert 'self-report assessment' in coaching and 'not a clinical diagnosis' in coaching
assert 'Former Fundraising and Development intern' in home
assert 'not mandatory stages' in home
assert 'A separate excerpt from the same testimonial' not in coaching
assert 'His style is heart-forward and grounding, but he also pushes. […] I leave our sessions' in coaching
assert '<video' not in coaching and '<iframe' not in coaching

class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = {}
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'meta':
            self.meta[attrs.get('name') or attrs.get('property')] = attrs.get('content')

for content in [home, work, summit, coaching]:
    parser = Metadata()
    parser.feed(content)
    assert parser.meta['description'] == parser.meta['og:description'] == parser.meta['twitter:description']
    assert parser.meta['og:title'] == parser.meta['twitter:title']

nav_expected = ['executive-coaching.html', 'services.html', 'offsites.html', 'speaking.html', 'about.html', 'https://tidycal.com/ascentric']
for page in ROOT.glob('*.html'):
    content = page.read_text()
    for nav_class, tag in [('nav__links', 'ul'), ('nav__mobile', 'div')]:
        nav = re.search(r'<' + tag + r' class="' + nav_class + r'"[^>]*>(.*?)</' + tag + '>', content, re.S).group(1)
        assert re.findall(r'href="([^"]+)"', nav) == nav_expected, (page, nav_class)
offsites = (ROOT / 'offsites.html').read_text()
assert 'Leadership Offsites &amp; Immersions | Ascentric' in offsites
assert 'Half-day or full-day' in offsites and 'Facilitation-only engagements are available' in offsites
assert 'outfitting, logistics, and safety' in offsites and 'Class IV is the leadership-development approach' in offsites
speaking = (ROOT / 'speaking.html').read_text()
assert 'A good talk should change<br> the conversation in the room.' in speaking
assert 'The Conditions That Grow Leaders' in speaking and 'interest=speaking#contact-form' in speaking
booking = (ROOT / 'coaching-session.html').read_text()
assert 'data-path="ascentric/ascentcoaching"' in booking
assert 'href="https://tidycal.com/ascentric/ascentcoaching"' in booking
print('PASS: coaching-first hierarchy, seven homepage sections, contextual proof, shared buyer navigation, explicit offsite scope, preserved speaking and booking, and private-detail safeguards.')

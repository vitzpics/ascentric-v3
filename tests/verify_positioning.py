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

rows = re.findall(r'<article class="sun-path">.*?href="([^"]+)"', home)
assert rows == ['executive-coaching.html', 'services.html#team-development', 'services.html#culture'], rows
assert home.count('<section') == 7
assert 'You don’t have to navigate what’s next alone.' in home
assert home.index('class="sun-paths"') < home.index('Featured Summit Session')
assert work.index('id="coaching"') < work.index('id="team-development"') < work.index('id="culture"')
for anchor in ['build-culture', 'cultivate-culture', 'change-culture', 'repair-culture']:
    assert work.count('id="' + anchor + '"') == 1, anchor
assert 'gap-figure' not in home + approach
assert 'gap-plot' not in home + approach
assert 'Three months.<br>Six conversations.' in work
assert 'Coaching and advisory' in work
for label in ['Culture Design', 'Culture Cultivation', 'Culture Transformation']:
    assert '<h3>' + label + '</h3>' in home and '<h3>' + label + '</h3>' in work
assert 'No ongoing engagement required.' in home and 'No ongoing engagement required.' in work
assert 'confidentiality' in work and 'confidentiality' in approach
assert set(re.findall(r'\$\d+(?:,\d{3})*', home + work + summit + coaching)) == {'$500'}
assert '$500 · 90 minutes · Virtual' in summit
assert 'Request a Summit Session' in summit and 'Book a Summit Session' not in summit
assert 'interest=summit-session#contact-form' in summit
assert 'not an instant booking or payment' in summit
assert '<strong>Amy Rader</strong><span>Colleague</span>' in home
for private_detail in ['FitLot', 'Plan Bs', 'Plan A', 'deprioritizing a side project', 'refocusing his energy', 'redirecting energy']:
    assert private_detail not in home + summit, private_detail
assert 'sun-story-photo sun-story-photo--portrait' in home
assert 'What does EQ-i 2.0 help us understand?' in coaching
assert 'self-report assessment' in coaching and 'not a clinical diagnosis' in coaching
assert 'Former Fundraising and Development intern' in home
assert 'not mandatory stages' in home
assert 'testimonial-carousel' not in home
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

print('PASS: seven-section warmer homepage, three practice areas, standalone $500 Summit Session, contextual proof, scope boundaries, and consistent metadata.')

"""Check the coaching-first review draft without external dependencies."""
from pathlib import Path
from html.parser import HTMLParser
import re

ROOT = Path(__file__).resolve().parents[1]
home = (ROOT / 'index.html').read_text()
work = (ROOT / 'services.html').read_text()
approach = (ROOT / 'approach.html').read_text()

rows = re.findall(r'<a class="practice-row[^\"]*" href="([^\"]+)"', home)
assert rows == ['services.html#coaching', 'services.html#team-development', 'services.html#culture'], rows
assert home.index('class="practices-section"') < home.index('class="founder-section')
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
assert not re.search(r'\$[\d,]+', home + work)

class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = {}
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'meta':
            self.meta[attrs.get('name') or attrs.get('property')] = attrs.get('content')

for content in [home, work]:
    parser = Metadata()
    parser.feed(content)
    assert parser.meta['description'] == parser.meta['og:description'] == parser.meta['twitter:description']
    assert parser.meta['og:title'] == parser.meta['twitter:title']

print('PASS: coaching-first order, culture paths, graph removed, scope boundaries, no rates, and consistent social metadata.')

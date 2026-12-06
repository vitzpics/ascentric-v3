"""Protect the December 5 editorial scope and accessible trail-map structure."""
from pathlib import Path
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
import re

ROOT = Path(__file__).resolve().parents[1]
pages = {name: (ROOT / name).read_text() for name in [
    'index.html', 'about.html', 'approach.html', 'services.html',
    'class-iv.html', 'class-iv-leadership.html'
]}
home, about, approach, work, river, learning = pages.values()
assert 'The art of leadership begins with curiosity.' in home
assert 'Executive coaching · Experiential leadership development' in home
assert 'BA, International Political Economics · Tulane University' in about
assert 'MA, International Relations · University of Westminster' in about
assert 'Florence' in about and 'It’s the reps.' in about
assert 'Sadhana Forest' in about and 'since I was fourteen' in about
assert 'Working across Hawaiʻi, Colorado, and remotely.' in about
assert 'We go beyond competencies.' in approach
comparison = approach.split('<table class="practice-comparison">')[1].split('</table>')[0]
assert comparison.count('<tr>') == 7
assert comparison.count('scope="col"') == 2
assert 'I take play seriously.' in approach and 'id="play"' in approach
assert '10.1002/job.2821' in approach and '10.1080/21594937.2017.1383000' in approach
assert 'no difference in psychological safety' in approach
assert 'Develop coaches and facilitators inside your organization.' in work
assert 'Every group is different.' in work
assert 'How we know the work is helping' in work
assert 'What does feeding a culture look like?' in work
for condition in ['belonging', 'challenge', 'ownership', 'reflection', 'contribution']:
    assert learning.count(f'<details id="condition-{condition}">') == 1
    assert learning.count(f'href="#condition-{condition}"') == 1
assert 'class="matrix-wrap"' not in learning
assert 'class="conditions"' not in learning
assert 'Great leaders need great crewmates.' in river
assert 'Leadership is situational.' in river
for page in pages.values():
    assert 'css/december-refinement.css?v=dec5-1' in page
    for withheld in ['Mary Katherine Heinemann', 'Avy', 'BCORC', 'Hogan', 'CultureCamp']:
        assert withheld not in page, withheld
for asset in ['leadership-terrain.svg', 'leadership-terrain-mobile.svg']:
    svg = ET.parse(ROOT / 'assets/illustrations' / asset).getroot()
    assert svg.get('viewBox') and svg.get('width') and svg.get('height')
    assert not svg.findall('.//{http://www.w3.org/2000/svg}script')
    assert not svg.findall('.//{http://www.w3.org/2000/svg}image')
assert home.count('class="testimonial-slide sun-quote"') == 5
assert '<strong>Jennifer Alpert</strong>' in home
assert '<strong>Adam Mejerson</strong>' in home
print('PASS: curiosity-led copy, verified degrees, five connected conditions, practical research caveats, and private-feedback exclusion.')

"""Render self-contained animated SVG cards from public GitHub metadata."""
import json
import os
from pathlib import Path
import urllib.request
import urllib.error
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = [
    ('swap-hack', 'Swap Hack', 'Turn real problems into working ideas.', 'JavaScript / Workers / D1', '#d5ef68'),
    ('syscallwarden', 'SyscallWarden', 'Follow the process. Inspect the evidence.', 'C / Go / Python / eBPF', '#9ce6cc'),
    ('ai-tool-permission-review', 'AI Tool Permission Review', 'Review scope, approvals and grant chains.', 'Python / Synthetic scenarios', '#d5b8ff'),
    ('incident-evidence-chain', 'Incident Evidence Chain', 'Trace each record back to its source.', 'Python / Evidence metadata', '#f3c38e'),
]

def shell(body, accent='#d5ef68', height=380):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="{height}" viewBox="0 0 800 {height}" role="img">
<style>
text{{font-family:Arial,sans-serif;fill:#f5f2e9}} .muted{{fill:#abbab2}} .accent{{fill:{accent}}}
.cursor{{animation:blink 1s steps(2,end) infinite}} .reveal{{animation:reveal 8s ease-in-out infinite}}
.dot{{animation:pulse 3s ease-in-out infinite}} .flow{{stroke-dasharray:10 12;animation:flow 3s linear infinite}}
@keyframes blink{{50%{{opacity:0}}}} @keyframes reveal{{0%,8%{{width:0}} 48%,88%{{width:730px}} 100%{{width:0}}}}
@keyframes pulse{{50%{{opacity:.35}}}} @keyframes flow{{to{{stroke-dashoffset:-88}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}} .reveal{{width:730px}}}}
</style><rect width="800" height="{height}" rx="24" fill="#162b22"/>
<rect x="1" y="1" width="798" height="{height-2}" rx="23" fill="none" stroke="#365044"/>
{body}</svg>'''

def metadata(repo):
    request = urllib.request.Request('https://api.github.com/repos/Harshil1072006/' + repo)
    token = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if token:
        request.add_header('Authorization', 'Bearer ' + token)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise

assets = ROOT / 'assets'
assets.mkdir(exist_ok=True)
for slug, title, summary, stack, color in PROJECTS:
    data = metadata(slug)
    stats = f"{data['stargazers_count']} stars / {data['forks_count']} forks / updated {data['pushed_at'][:10]}" if data else 'Explore the live website'
    body = f'''<defs><clipPath id="typing"><rect class="reveal" x="35" y="104" width="730" height="60"/></clipPath></defs>
<circle class="dot" cx="40" cy="38" r="6" fill="{color}"/><text x="58" y="44" font-size="15" class="muted">PROJECT / {escape(stack)}</text>
<text x="35" y="93" font-size="34" font-weight="700">{escape(title)}</text>
<g clip-path="url(#typing)"><text x="35" y="140" font-size="23">{escape(summary)}</text></g>
<path class="flow" d="M75 226 H720" fill="none" stroke="{color}" stroke-width="3"/>
<g fill="#eee9da" stroke="#eee9da"><rect x="55" y="190" width="115" height="72" rx="8"/><rect x="340" y="190" width="115" height="72" rx="8"/><rect x="625" y="190" width="115" height="72" rx="8"/></g>
<g font-family="Arial" font-size="19" font-weight="700" text-anchor="middle"><text x="112" y="233" style="fill:#162b22">INPUT</text><text x="397" y="233" style="fill:#162b22">REVIEW</text><text x="682" y="233" style="fill:#162b22">EVIDENCE</text></g>
<text x="35" y="316" font-size="16" class="muted">{stats}</text>
<text x="35" y="350" font-size="17" class="accent">OPEN PROJECT ↗</text><text x="765" y="350" text-anchor="end" font-size="13" class="muted">GitHub snapshot / UTC</text>'''
    if slug == 'swap-hack':
        body = body.replace('INPUT</text>', 'BRIEF</text>').replace('REVIEW</text>', 'BUILD</text>').replace('EVIDENCE</text>', 'SHARE</text>')
    (assets / (slug + '-animated.svg')).write_text(shell(body, color))
hero = '''<defs><clipPath id="typing"><rect class="reveal" x="35" y="118" width="730" height="44"/></clipPath></defs>
<text x="35" y="49" font-size="16" class="accent">HARSHIL PANCHAL / PROJECT PORTFOLIO</text>
<text x="35" y="106" font-size="43" font-weight="700">Security through building.</text>
<g clip-path="url(#typing)"><text x="35" y="149" font-size="22" class="muted">Application security · Defensive labs · DevSecOps</text></g>
<path class="flow" d="M35 190 H765" stroke="#d5ef68" stroke-width="2"/>
<text x="35" y="225" font-size="22" font-weight="700">Every vulnerability has a story—I make sure</text>
<text x="35" y="256" font-size="22" font-weight="700">attackers don’t write the ending.</text>
<text x="35" y="297" font-size="16" class="muted">Cybersecurity | Penetration Testing | Full-Stack Development |</text>
<text x="35" y="322" font-size="16" class="muted">System design | AI Solutions &amp; Automations</text>'''
(assets / 'portfolio-hero.svg').write_text(shell(hero, height=355))

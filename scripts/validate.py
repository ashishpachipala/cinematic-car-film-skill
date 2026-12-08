from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
skill = root / 'skills/cinematic-car-film/SKILL.md'
text = skill.read_text(encoding='utf-8-sig')
assert re.match(r'---\s*\nname: cinematic-car-film\s*\ndescription: .+\n---', text), 'Invalid skill frontmatter'
for relative in ('references/INDEX.md', 'agents/openai.yaml'):
    assert (skill.parent / relative).is_file(), relative
for relative in ('about/ASSET_SHEET_PROMPTS.md', 'examples/video/original-race-26s.mp4', 'examples/video/trim-22s.mp4'):
    assert (root / relative).is_file(), relative
assert len(list((root / 'examples/cars').glob('*.png'))) == 15
assert len(list((root / 'examples/character').glob('*.png'))) == 5
assert len(list((skill.parent / 'references/history').glob('*.md'))) >= 15
print('Skill metadata, resources, 15 cars, 5 character sheets and 2 videos verified.')

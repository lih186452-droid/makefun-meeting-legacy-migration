from pathlib import Path

line = "Not asleep—I've been playing dead since 4:06 because Janet just asked for volunteers to own the 2019 legacy migration. Did it work?"
limit = 160
assert len(line) <= limit
output = Path('/output')
output.mkdir(parents=True, exist_ok=True)
(output / 'entry.txt').write_text(line + '\n', encoding='utf-8')

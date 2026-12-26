from pathlib import Path

line = "Not asleep—I've been playing dead since 4:06 because Janet just asked for volunteers to own the 2019 legacy migration. Did it work?"
source = (Path(__file__).parent / 'main.py').read_text(encoding='utf-8')
assert line in source
assert len(line) <= 160
print('OK')

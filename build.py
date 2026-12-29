"""Rebuild the offline reader and the bilingual workbook from course.txt."""
from pathlib import Path
import json
import html

root = Path(__file__).resolve().parent
lab = (root / 'agent.py').exists()
lines = (root / 'course.txt').read_text(encoding='utf8').splitlines()
assert lines and len(lines) % 2 == 0
rows = [line.split('|') for line in lines]
assert all(len(row) == 7 and all(row) and row[5] != row[6] for row in rows)
data = list(zip(rows[::2], rows[1::2]))
reader = (root / 'reader.html').read_text(encoding='utf8')
safe = [[[html.escape(field, quote=False) for field in row] for row in pair] for pair in data]
reader = reader.replace('__LAB__', json.dumps(lab)).replace('__DATA__', json.dumps(safe,ensure_ascii=False))
(root / 'index.html').write_text(reader,encoding='utf8')
book = '# Dentro de la Caja Negra\n\n[Español](#es) · [English](#en)\n\n'
for en,code in enumerate(['ES','EN']):
    book += f'## {code}\n\n'
    for i,pair in enumerate(data,1):
        title,intro,task,answer,q,yes,no=pair[en]
        a,b = (no,yes) if i in (1,4,5,7,10,11,15) else (yes,no)
        label = 'Your turn' if en else 'A tu turno'
        solution = 'Solution' if en else 'Solución'
        book += f"""### {i:02} · {title}

{intro}

**{label}**

{task}

**{q}**

- A. {a}
- B. {b}

<details>
<summary>{solution}</summary>

{answer}

**{yes}**

</details>

"""
(root / 'Cuaderno.md').write_text(book,encoding='utf8')

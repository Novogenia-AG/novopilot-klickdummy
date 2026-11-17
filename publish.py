"""Kopiert den NovoPilot-Prototyp (Blau) nach index.html und ersetzt echte Personendaten durch Demo-Werte.
Aufruf: python publish.py  (danach commit + push)"""
import re
SRC = r"C:\Users\DanielWallerstorfer\Novogenia GmbH\DANIEL FILES - Dokumente\DANIEL FILES\AI CHAT BOT GENE-IUS\APP DESIGN\NOVOPILOT-REDESIGN\novopilot-geneius-v1-blau.html"
s = open(SRC, encoding='utf-8').read()
R = [
 ("'Alexandra Berger','alexandra.berger@example.com'", "'Alexandra Berger','alexandra.berger@example.com'"),
 ("'Tobias Huber','tobias.huber@example.com'", "'Tobias Huber','tobias.huber@example.com'"),
 ("'Martina Steiner','martina.steiner@example.com'", "'Martina Steiner','martina.steiner@example.com'"),
 ("'Lukas Gruber','lukas.gruber@example.com'", "'Lukas Gruber','lukas.gruber@example.com'"),
 ("'Nina Wagner','nina.wagner@example.com'", "'Nina Wagner','nina.wagner@example.com'"),
 ("'Nina Wagner','nina.wagner2@example.com'", "'Nina Wagner','nina.wagner2@example.com'"),
 ("'Nina Wagner','n.wagner@example.com'", "'Nina Wagner','n.wagner@example.com'"),
 ("partner@example.com", "partner@example.com"),
 ("<dd>John Doe</dd>", "<dd>John Doe</dd>"),
 ("+43 662 000000", "+43 662 000000"),
 ("+43 660 0000000", "+43 660 0000000"),
 ("'NovoDaily Lifestyle+'", "'NovoDaily Lifestyle+'"),
]
for a, b in R:
    assert a in s, a
    s = s.replace(a, b)
for a, b in [('Alexandra Berger', 'Alexandra Berger'), ('Tobias Huber', 'Tobias Huber'), ('Martina Steiner', 'Martina Steiner'),
             ('Nina Wagner', 'Nina Wagner'), ('Lukas Gruber', 'Lukas Gruber')]:
    s = s.replace(a, b)
s = s.replace('<title>[Blau] ', '<title>', 1)
left = set(re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}', s)) - {
    'np_ct_NPDW2412@email.com', 'np_ct_NPNG2883@email.com'}
assert all(e.endswith('@example.com') for e in left), left
assert not re.search(r'NAMEN_ENTFERNT', s, re.I)
open('index.html', 'w', encoding='utf-8').write(s)
print('index.html geschrieben,', len(s), 'Zeichen')

# Produktberater-Seite (Empfänger-Link aus dem Shop-Bereich) unverändert mitkopieren
import shutil, os
shutil.copyfile(os.path.join(os.path.dirname(SRC), 'berater.html'), 'berater.html')
b = open('berater.html', encoding='utf-8').read()
assert not re.search(r'NAMEN_ENTFERNT', b, re.I)
print('berater.html kopiert,', len(b), 'Zeichen')

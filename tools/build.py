"""Izgradi verzije aplikacije za svaku firmu iz glavnog index.html (Vodopija)."""
import os, shutil, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
import base64
def logo(f):
    return 'data:image/png;base64,'+base64.b64encode(open(os.path.join(ROOT,'tools','logos',f),'rb').read()).decode()
FIRME = {
  'buildup': {
    'ime': 'Solitudo',
    'firma': "const VODO={naziv:'SOLITUDO d.o.o.',old:['BUILD UP d.o.o.'],adresa:'Mlini',tel:'',logo:'"+logo('buildup.png')+"'};",
  },
  'alfaplan': {
    'ime': 'Alfaplan',
    'firma': "const VODO={naziv:'ALFAPLAN GRAĐENJE d.o.o.',adresa:'Marka Marojice 3, 20000 Dubrovnik',tel:'Tel: +385 20 333 030, Fax: +385 20 333 031, Mob: +385 91 1333 329',web:'www.alfaplan.hr',logo:'"+logo('alfaplan.png')+"'};",
  },
  'palata': {
    'ime': 'Palata',
    'firma': "const VODO={naziv:'PALATA d.o.o.',adresa:'Put Izvora 13, Komolac',oib:'80666047776',tel:'Tel/fax: 020 456 288'};",
  },
}
VODO_LINE = next(l for l in src.split('\n') if l.startswith('const VODO='))
for folder, c in FIRME.items():
    out = src.replace(VODO_LINE, c['firma'])
    out = out.replace('GradiPro - Vodopija', 'GradiPro - ' + c['ime'])
    out = out.replace('- Vodopija</em>', '- ' + c['ime'] + '</em>')
    out = out.replace('GradiPro-Vodopija-kopija', 'GradiPro-' + c['ime'] + '-kopija')
    assert 'Vodopija' not in out and 'VODOPIJA' not in out, 'ostao naziv Vodopija'
    d = os.path.join(ROOT, folder); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)
    for f in ['sw.js', 'icon-180.png', 'icon-192.png', 'icon-512.png', 'vercel.json']:
        own = os.path.join(ROOT, 'tools', 'icons', folder, f)
        shutil.copy(own if os.path.exists(own) else os.path.join(ROOT, f), os.path.join(d, f))
    m = json.load(open(os.path.join(ROOT, 'manifest.webmanifest'), encoding='utf-8'))
    m['name'] = 'GradiPro - ' + c['ime']
    m['description'] = 'Ponude, troškovnici i kalkulatori za gradnju – ' + c['firma'].split("naziv:'")[1].split("'")[0]
    json.dump(m, open(os.path.join(d, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('ok', folder)

"""Render a local, offline blueprint from the plain JSON specified in references/blueprint.md."""
import argparse,base64,json,math,re
from copy import deepcopy
from pathlib import Path
from urllib.parse import urlparse

def require(test, message):
    if not test:
        raise ValueError(message)

def check_text(record, keys):
    for k in keys.split():
        require(isinstance(record[k],str) and record[k].strip(),k)

def nonnegative(x):
    return type(x) in (float,int) and math.isfinite(x) and x >= 0

def fields(obj, allowed):
    require(isinstance(obj,dict) and not set(obj)-set(allowed.split()),
            'Remove extra fields before export')

def pairs(values):
    return isinstance(values,list) and all(isinstance(pair,list) and len(pair)==2 for pair in values)

def render(d,logo=None):
    fields(d,'name brand by title decision identity accent roles sections sources costs')
    require(pairs(d['sources']),'Expected source list')
    check_text(d,'name brand by title decision identity accent')
    require(re.fullmatch('#[A-Fa-f0-9]{6}',d['accent']),'Use six hex digits')
    require(d['roles'] and d['sections'],'Missing roles or sections')
    d=deepcopy(d)
    require(isinstance(d['roles'],list) and isinstance(d['sections'],list),'Expected lists')
    for r in d['roles']:
        fields(r,'role benefit spaces')
        check_text(r,'role benefit')
        require(r['spaces'],'Missing destination')
        require(isinstance(r['spaces'],list),'Expected space list')
        for i,s in enumerate(r['spaces']):
            fields(s,'name headline body action after locked')
            check_text(s,'name')
            if s['locked'] is True:
                # Do not serialize protected content, even in the print view or JSON.
                s = dict(name=s['name'], locked=True, headline='Members only',
                         body='This space requires access.', action='Preview access',
                         after='Members with access can open this space.')
                r['spaces'][i] = s
            check_text(s,'headline body action after')
            require(type(s['locked']) is bool,'locked must be true or false')
    for section in d['sections']:
        fields(section,'heading rows')
        check_text(section,'heading')
        require(section['rows'] and pairs(section['rows']) and all(isinstance(v,str) and v.strip() for a,b in section['rows'] for v in (a,b)),'Invalid rows')
    for label,url in d['sources']:
        u=urlparse(url)
        require(isinstance(label,str) and not u.query and not u.fragment and u.scheme=='https' and u.hostname and not u.username and not u.password,'Invalid source')
    if 'costs' in d:
        c=d['costs']
        fields(c,'basis currency current transition options')
        check_text(c,'basis currency')
        require(re.fullmatch('[A-Z]{3}',c['currency']),'Use a three-letter currency code')
        require(nonnegative(c['current']) and nonnegative(c['transition']) and c['options'] and pairs(c['options']) and all(isinstance(name,str) and name.strip() and nonnegative(n) for name,n in c['options']),'Invalid costs')
    require(not re.search(r'[\w.+-]+@[\w.-]+\.[a-z]{2,}|\b(?:pub|sub|subscr|seg)_[a-f0-9-]{8,}|https?://[^\s"]*[?#]',json.dumps(d,ensure_ascii=False),re.I),
            'Remove email addresses, private identifiers and parameterized URLs before export')
    d=dict(d,logo='')
    if logo:
        require(logo.stat().st_size<=2000000,'Logo must be under 2 MB')
        data=logo.read_bytes()
        fmt=next((f for sig,f in [(b'\x89PNG\r\n\x1a\n','png'),(b'\xff\xd8\xff','jpeg'),(b'RIFF','webp')] if data.startswith(sig)),None)
        require(fmt and (fmt!='webp' or data[8:12]==b'WEBP'),'Expected PNG, JPG or WebP')
        d['logo']='data:image/'+fmt+';base64,'+base64.b64encode(data).decode()
    raw=json.dumps(d,ensure_ascii=True,allow_nan=False).replace('<',r'\u003c')
    return Path(__file__).with_name('template.html').read_text(encoding='utf8').replace('SMART_DATA',raw)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--logo',type=Path)
    args=p.parse_args()
    args.output.write_text(render(json.loads(args.source.read_text(encoding='utf8')),args.logo),encoding='utf8')

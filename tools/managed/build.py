import os, sys, re, importlib
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
out = os.path.join(here, '..', '..', 'managed')
pages = {}
for name in ['audit', 'scorecard', 'playbook', 'hub']:
    try:
        m = importlib.import_module(name)
    except ModuleNotFoundError as e:
        if e.name == name: continue
        raise
    pages[name] = m.page()
for name, html in pages.items():
    bad = re.findall(r'[–—]', html)
    if bad: sys.exit(f'{name}: {len(bad)} em/en dashes found')
    d = out if name == 'hub' else os.path.join(out, name)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(html)
    print(name, len(html))

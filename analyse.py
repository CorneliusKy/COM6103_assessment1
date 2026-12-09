import csv
import json
import re
from collections import defaultdict
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parent
COLUMNS = {
    'storage4': ['128 GB', '256 GB', '512 GB', '1 TB'],
    'desktop5': ['256 GB', '512 GB', '1 TB', '4 TB', '8 TB'],
    'watch7': ['Aluminium / Sport Loop', 'Titanium / Sport Loop', 'Aluminium / Milanese Loop',
               'Titanium / Milanese Loop', 'Titanium / Alpine Loop', 'Titanium / Trail Loop',
               'Titanium / Titanium Milanese Loop'],
    'display1': ['As listed']
}

def prepare():
    clean = []
    audit = dict(source_rows=0, cells=0, structural_gaps=0, pre_credit_cells=0)
    seen = set()
    with (ROOT/'data/source_cells.csv').open(encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f):
            if row['model'] in seen:
                raise ValueError('Duplicate source model: ' + row['model'])
            seen.add(row['model'])
            audit['source_rows'] += 1
            configs = COLUMNS[row['columns']]
            tokens = row['tokens'].split('|')
            if len(tokens) != len(configs) or all(t == '–' for t in tokens):
                raise ValueError('Invalid source row: ' + row['model'])
            for index, (config, token) in enumerate(zip(configs, tokens)):
                audit['cells'] += 1
                if token == '–':
                    audit['structural_gaps'] += 1
                    continue
                marked = token.startswith('(') and token.endswith(')')
                number = token[1:-1] if marked else token
                if not re.fullmatch(r'[1-9]\d{0,2}(,\d{3})*', number):
                    raise ValueError('Unexpected footprint cell: ' + token)
                audit['pre_credit_cells'] += int(marked)
                clean.append(dict(category=row['category'], model=row['model'], config=config,
                                  kg=int(number.replace(',', '')), page=int(row['page']),
                                  column=index+1, pre_credit_flag=marked))
    return clean,audit

def compare(rows, rule, exclude):
    models = defaultdict(list)
    for r in rows:
        if exclude and r['model']=='Mac Pro (2023)':
            continue
        models[r['model']].append(r)
    selected = [sorted(items,key=lambda r:r['column'])[0 if rule=='first' else -1]
                for items in models.values()]
    result = []
    for category in sorted({r['category'] for r in selected}):
        values = [r['kg'] for r in selected if r['category']==category]
        result.append(dict(category=category,n=len(values),mean=mean(values),median=median(values),
                           low=min(values),high=max(values)))
    return selected,result

def matched_phones(rows):
    phones = defaultdict(dict)
    for r in rows:
        if r['category']=='Smartphones':
            phones[r['model']][r['config']]=r['kg']
    pairs=[]
    for model,values in phones.items():
        for start,end in [('128 GB','256 GB'),('256 GB','512 GB'),('128 GB','512 GB')]:
            if start in values and end in values:
                delta=values[end]-values[start]
                pairs.append(dict(model=model,start=start,end=end,base=values[start],
                                  upper=values[end],delta=delta,percent=100*delta/values[start]))
    return pairs

def save_csv(name, rows):
    with (ROOT/'outputs'/name).open('w',newline='',encoding='utf-8-sig') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)

def main():
    (ROOT/'outputs').mkdir(exist_ok=True)
    clean,audit=prepare()
    cases,summary_rows={},[]
    for rule in ['first','last']:
        for exclude in [False,True]:
            selected,summary=compare(clean,rule,exclude)
            key=f'{rule}-{int(exclude)}'
            cases[key]=dict(selected=selected,summary=summary)
            summary_rows.extend(dict(rule=rule,exclude_mac_pro=exclude,**r) for r in summary)
    pairs=matched_phones(clean)
    save_csv('configurations.csv',clean)
    save_csv('category_statistics.csv',summary_rows)
    save_csv('matched_phones.csv',pairs)
    payload=dict(audit=audit, rows=clean,cases=cases,pairs=pairs)
    encoded=json.dumps(payload,ensure_ascii=False,allow_nan=False).replace('<','\\u003c')
    template=(ROOT/'presentation/template.html').read_text(encoding='utf-8')
    refs=(ROOT/'presentation/references.html').read_text(encoding='utf-8')
    (ROOT/'Apple_footprint_dashboard.html').write_text(
        template.replace('__REFERENCES__',refs).replace('__DATA__',encoded),encoding='utf-8')
    return payload

if __name__=='__main__':
    a=main()
    print('Rebuilt dashboard and three CSV files.',a['audit'])

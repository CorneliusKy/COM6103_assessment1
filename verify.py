"""Independently reconcile the CSV exports and embedded dashboard data with the input."""
import csv
from collections import Counter, defaultdict
import json
import re
from math import isclose
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def read_csv(name):
    with (ROOT/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

def centre(values):
    ordered=sorted(values)
    n=len(values)
    return (ordered[(n-1)//2]+ordered[n//2])/2

def main():
    source=read_csv('data/source_cells.csv')
    clean=read_csv('outputs/configurations.csv')
    exported={ (r['model'],int(r['column'])):r for r in clean}
    assert len(exported)==len(clean)==58 and len(source)==25
    expected=defaultdict(list)
    flag_count=gaps=0
    for row in source:
        for col,cell in enumerate(row['tokens'].split('|'),1):
            key=(row['model'],col)
            if cell=='–':
                gaps+=1
                assert key not in exported
                continue
            value=int(re.sub('[^0-9]','',cell))
            out=exported[key]
            assert int(out['kg'])==value and out['category']==row['category'] and out['page']==row['page']
            flagged='(' in cell
            assert (out['pre_credit_flag']=='True')==flagged
            flag_count+=flagged
            expected[(row['category'],row['model'])].append(value)
    assert gaps==52 and flag_count==13
    assert [int(exported[('iPhone 16',i)]['kg']) for i in (1,2,3)]==[56,61,74]
    assert int(exported[('Mac mini M4 (2024)',1)]['kg'])==32
    stats=read_csv('outputs/category_statistics.csv')
    assert len(stats)==20
    for row in stats:
        values=[v[0 if row['rule']=='first' else -1] for (cat,model),v in expected.items()
                if cat==row['category'] and not (row['exclude_mac_pro']=='True' and model=='Mac Pro (2023)')]
        assert int(row['n'])==len(values)
        assert (int(row['low']),int(row['high']))==(min(values),max(values))
        assert isclose(float(row['mean']),sum(values)/len(values)) and isclose(float(row['median']),centre(values))
    for rule in ['first','last']:
        for excluded in ['True','False']:
            subset=[r for r in stats if r['rule']==rule and r['exclude_mac_pro']==excluded]
            for metric in ['mean','median']:
                assert [r['category'] for r in sorted(subset,key=lambda r:float(r[metric]),reverse=True)]==[
                    'Displays','Desktops','Tablets','Smartphones','Watches']
    lookup={(r['model'],r['config']):int(r['kg']) for r in clean}
    pairs=read_csv('outputs/matched_phones.csv')
    assert Counter((r['start'],r['end']) for r in pairs)=={('128 GB','256 GB'):6,('128 GB','512 GB'):6,('256 GB','512 GB'):7}
    for r in pairs:
        a=lookup[r['model'],r['start']];b=lookup[r['model'],r['end']]
        assert int(r['delta'])==b-a and isclose(float(r['percent']),100*(b-a)/a)
    html=(ROOT/'Apple_footprint_dashboard.html').read_text(encoding='utf-8')
    match=re.search(r'const data\s*=\s*(\{.*?\});\s*const el\s*=',html,re.DOTALL)
    if match is None:
        raise AssertionError('Could not find embedded dashboard data')
    data=json.loads(match.group(1))
    assert data['audit']['cells']==110 and len(data['rows'])==58
    for rec in data['rows']:
        assert lookup[rec['model'],rec['config']]==rec['kg']
    for key,c in data['cases'].items():
        rule,drop=key.split('-')
        for actual in c['summary']:
            row=next(r for r in stats if r['category']==actual['category'] and r['rule']==rule and (r['exclude_mac_pro']=='True')==(drop=='1'))
            for field in ['n','mean','median','low','high']:assert isclose(float(row[field]),actual[field])
    print('PASS: source cells, 58 configurations, 20 category summaries, 8 rankings, 19 storage pairs and dashboard data.')

if __name__=='__main__':
    main()

#!/usr/bin/env python3
"""Simple stdlib validator supplied for future AtlasStore Git exercises."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(rel): return json.loads((ROOT/rel).read_text(encoding='utf-8'))
products=load('data/products.json')
settings=load('data/site-settings.json')
assert isinstance(products,list) and products, 'Products must be a non-empty list'
ids=[]
for p in products:
    assert isinstance(p,dict), 'Product must be an object'
    assert isinstance(p.get('id'),str) and p['id'].strip(), 'Product id required'
    assert isinstance(p.get('name'),str) and p['name'].strip(), 'Product name required'
    assert isinstance(p.get('category'),str) and p['category'].strip(), 'Category required'
    assert type(p.get('price_usd')) in (int,float) and p['price_usd']>0, 'Positive numeric USD price required'
    assert type(p.get('active')) is bool, 'active must be boolean'
    ids.append(p['id'])
assert len(set(ids))==len(ids), 'Product IDs must be unique'
assert settings.get('currency')=='USD', 'Currency must be USD'
assert isinstance(settings.get('storeName'),str) and settings['storeName'].strip()
assert isinstance(settings.get('banner',{}).get('message'),str) and settings['banner']['message'].strip()
for name in ['index.html','products.html','shipping.html','styles.css']:
    assert (ROOT/'site'/name).is_file(), f'Missing: site/{name}'
print('AtlasStore check passed: products, settings and website files are valid.')

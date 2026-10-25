#!/usr/bin/env python3
"""CodeKid: produce an ER diagram only from read-only Laravel Schema metadata.

This script does not connect to databases. It does not infer foreign keys where none are
recorded, and does not claim it has verified an application unless genuine metadata is supplied.
Usage:
  py Build-ER-From-Real-Schema.py CodeKid_Evidence_YYYYMMDD_HHMMSS/schema_inventory.json
"""
import json,sys,re
from pathlib import Path

def mermaid_name(s):
    return re.sub(r'[^A-Za-z0-9_]', '_', s).upper()

def norm(x):
    return str(x or '').strip().lower()

def main(file):
    p=Path(file)
    obj=json.loads(p.read_text(encoding='utf-8-sig'))
    tables={name:val for name,val in obj.get('tables',{}).items() if val.get('exists')}
    lines=['erDiagram', '%% GENERATED FROM ACTUAL SCHEMA METADATA — no assumed foreign keys']
    notes=['CodeKid ER verification notes','============================','Source: '+str(p),'UTC collection: '+str(obj.get('collected_at_utc','not recorded')),'Database driver: '+str(obj.get('connection_driver','unknown')),'']
    for name,data in tables.items():
        id=mermaid_name(name)
        lines.append(f'  {id} {{')
        pk={norm(c) for ix in data.get('indexes',[]) if ix.get('primary') for c in ix.get('columns',[])}
        fk={norm(c) for f in data.get('foreign_keys',[]) for c in f.get('columns',[])}
        for col in data.get('columns',[]):
            cname=mermaid_name(col.get('name','unknown'))
            ctype=mermaid_name(col.get('type','TEXT'))
            if len(ctype)>32: ctype=ctype[:32]
            flags=[]
            if norm(col.get('name')) in pk: flags.append('PK')
            if norm(col.get('name')) in fk: flags.append('FK')
            key=','.join(flags)
            lines.append(f'    {ctype} {cname} {key}'.rstrip())
        lines.append('  }')
    if not tables: notes.append('No existing tables were recorded. No database ER can be verified.')
    for child,data in tables.items():
        for f in data.get('foreign_keys',[]):
            parent=f.get('foreign_table')
            if not parent or parent not in tables:
                notes.append(f'Foreign key on {child}: missing table metadata {parent!r}; omitted from ER.')
                continue
            cols=[norm(c) for c in f.get('columns',[])]
            nullable=any(col.get('nullable') for col in data.get('columns',[]) if norm(col.get('name')) in cols)
            unique=any(ix.get('unique') or ix.get('primary') for ix in data.get('indexes',[]) if set(map(norm,ix.get('columns',[])))==set(cols))
            left='o|' if nullable else '||'
            right='o|' if unique else 'o{'
            label='_'+ '_'.join(cols) if cols else 'FK'
            lines.append(f'  {mermaid_name(parent)} {left}--{right} {mermaid_name(child)} : "{label}"')
            notes.append(f'{child} -> {parent}: FK {cols}; child FK nullable={nullable}; FK key unique={unique}; cardinalities from constraints only.')
    for expected in ['challenge_attempts','project_blocks','child_profiles','users']:
        if expected not in tables: notes.append(f'Missing/undetected table: {expected}')
    fklinks={(child,norm(f.get('foreign_table'))) for child,t in tables.items() for f in t.get('foreign_keys',[])}
    for child,parent in [('challenge_attempts','challenges'),('project_blocks','projects'),('child_profiles','users')]:
        if child in tables and (child,parent) not in fklinks:
            notes.append(f'NEEDS ACTION: no database-enforced FK found for {child} -> {parent}; check migrations/models.')
    for tb in ['users','child_profiles']:
        if tb in tables:
            notes.append(f'{tb}: columns = '+', '.join(c.get('name','') for c in tables[tb].get('columns',[])))
    notes.append('')
    if 'role_counts' in obj:
        notes.append('Role counts (aggregated only): '+json.dumps(obj['role_counts'],ensure_ascii=False))
        notes.append('Do not delete Teacher records or alter roles before reviewing foreign-key dependencies and approval.')
    notes.append('Scope: this diagram verifies database-level constraints from the collected metadata; it does not prove endpoint authorization or live UI behavior.')
    out=p.with_name('CodeKid_Verified_Database_ER.mmd');out.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    n=p.with_name('CodeKid_Schema_Review.txt');n.write_text('\n'.join(notes)+'\n',encoding='utf-8')
    print('Created:',out,'and',n)

if __name__=='__main__':
    if len(sys.argv)!=2:
        print('Usage: py Build-ER-From-Real-Schema.py <schema_inventory.json>');sys.exit(2)
    main(sys.argv[1])

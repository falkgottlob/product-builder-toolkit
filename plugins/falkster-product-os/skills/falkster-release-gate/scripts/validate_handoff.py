#!/usr/bin/env python3
"""Validate a local handoff JSON. Offline; no networking or side effects. Python 3.10+ and jsonschema."""
import argparse, json, sys
from pathlib import Path
from jsonschema import Draft202012Validator

def validate(record, schema):
    errors = [f'{e.json_path}: {e.message}' for e in Draft202012Validator(schema).iter_errors(record)]
    if errors: return errors
    ids = {e['id'] for e in record['evidence']}
    for key in ('evidence','checks','actions'):
        a = [e['id'] for e in record[key]]
        if len(set(a)) != len(a): errors.append(f'{key}: duplicate ID')
    for group in ('claims','decisions','checks'):
        for i, item in enumerate(record[group]):
            missing=set(item['evidence_ids'])-ids
            if missing: errors.append(f'{group}[{i}]: unknown evidence IDs {sorted(missing)}')
    for c in record['claims']:
        if c['kind'] in {'observed','calculated','contradicted'} and not c['evidence_ids']:
            errors.append('Observed/calculated/contradicted claim requires evidence')
        if c['kind']=='calculated' and not c['method'].strip(): errors.append('Calculated claim requires method')
    for c in record['checks']:
        if c['status']=='pass' and not c['evidence_ids']: errors.append(f"{c['id']}: pass requires evidence")
        if c['status']=='not-applicable' and (not c['reviewer'].strip() or c['reviewer'].lower()=='unassigned' or not c['reason'].strip()):
            errors.append(f"{c['id']}: not-applicable requires reviewer and reason")
    for d in record['decisions']:
        if d['scope']=='release' and d['decision']=='go':
            if not d['evidence_ids'] or d['owner'].strip().lower() in {'unassigned','unknown',''}:
                errors.append('Release go requires evidence and owner')
            if not any(c['mandatory'] and c['status']=='pass' for c in record['checks']): errors.append('Release go requires at least one mandatory passed check')
            for c in record['checks']:
                if (c['mandatory'] or c['severity']=='critical') and c['status'] not in {'pass','not-applicable'}:
                    errors.append(f"Release go blocked by {c['id']}: {c['status']}")
            if record['run_mode'] in {'planning','simulation'}: errors.append('Planning/simulation cannot authorize release go')
    for a in record['actions']:
        consequential=a['class'] in {'consequential-write','external-send','destructive','sensitive-transfer'}
        mutation=a['class'] not in {'read','draft'}
        if consequential and a['status'] in {'approved','running','succeeded','failed','partial','unknown'} and not a['approval_ref']:
            errors.append(f"{a['id']}: consequential action requires approval reference")
        if mutation and a['status'] in {'succeeded','partial'} and not a['receipt_ref']:
            errors.append(f"{a['id']}: mutation status requires receipt")
        if mutation and a['status'] in {'running','succeeded','partial','failed','unknown'} and record['run_mode'] in {'planning','simulation'}:
            errors.append(f"{a['id']}: planning/simulation cannot record real mutation")
    return errors

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('record',type=Path);p.add_argument('--schema',type=Path,default=Path(__file__).with_name('schema.json'))
    a=p.parse_args()
    try: errs=validate(json.loads(a.record.read_text()),json.loads(a.schema.read_text()))
    except (OSError,ValueError) as e: print(e,file=sys.stderr);return 2
    if errs: print('\n'.join(errs),file=sys.stderr);return 1
    print('Structural/consistency validation passed; truth, authorization and live behavior still require verification.');return 0
if __name__=='__main__': sys.exit(main())

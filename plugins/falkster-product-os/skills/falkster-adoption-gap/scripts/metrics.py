#!/usr/bin/env python3
"""Offline deterministic product metrics. No network, no writes. Read a JSON object from stdin; print JSON. Python 3.10+."""
import argparse, json, sys
from decimal import Decimal, InvalidOperation, localcontext

def number(x,name,nonnegative=True):
    if isinstance(x,bool) or x is None: raise ValueError(f'{name} must be a finite number')
    try: v=Decimal(str(x))
    except (InvalidOperation,ValueError): raise ValueError(f'{name} must be a finite number') from None
    if not v.is_finite() or (nonnegative and v<0): raise ValueError(f'{name} must be finite'+(' and nonnegative' if nonnegative else ''))
    return v

def count(x,name):
    v=number(x,name)
    if v!=v.to_integral_value(): raise ValueError(f'{name} must be an integer')
    return v

def ratio(n,d):return n/d if d else None

def fmt(v):
    if v is None:return None
    if isinstance(v,Decimal): return str(v.normalize()) if v else '0'
    if isinstance(v,dict):return {k:fmt(x) for k,x in v.items()}
    if isinstance(v,list):return [fmt(x) for x in v]
    return v

def calculate(mode,d):
    if not isinstance(d,dict):raise ValueError('input must be a JSON object')
    if mode=='outcomes':
        names=['eligible','exposed','successful','repeat_successful']
        v=[count(d[n],n) for n in names]
        if any(a<b for a,b in zip(v,v[1:])):raise ValueError('Expected nested cohort counts: eligible >= exposed >= successful >= repeat_successful')
        a,b,c,e=v
        return {'counts':dict(zip(names,v)), 'exposure_rate':ratio(b,a), 'success_per_eligible':ratio(c,a),'success_per_exposed':ratio(c,b),'repeat_per_successful':ratio(e,c),'repeat_per_eligible':ratio(e,a),'warning':'Rates are fractions, not percentages. Nested cohort and consistent window assumed; no causal inference.'}
    if mode=='unit-economics':
        attempts=count(d['attempts'],'attempts');success=count(d['successes'],'successes')
        if success>attempts:raise ValueError('successes cannot exceed attempts')
        if not isinstance(d['costs'],dict) or not d['costs']:raise ValueError('costs must be a nonempty object')
        costs={k:number(v,k) for k,v in d['costs'].items()};total=sum(costs.values(),Decimal(0));rev=number(d['revenue'],'revenue') if d.get('revenue') is not None else None
        return {'attempts':attempts,'successes':success,'costs':costs,'total_cost':total,'cost_per_success':ratio(total,success),'success_rate':ratio(success,attempts),'revenue':rev,'revenue_per_success':ratio(rev,success) if rev is not None else None,'gross_margin_fraction':ratio(rev-total,rev) if rev is not None else None,'warning':'Requires aligned period, currency, revenue and cost basis. Include failed attempts, human rework and allocated costs where relevant. Zero denominator yields null; partial costs are not full margin.'}
    if mode=='metric-change':
        baseline=number(d['baseline'],'baseline',False);current=number(d['current'],'current',False);rate=d.get('rate',False)
        if not isinstance(rate,bool):raise ValueError('rate must be true or false')
        if rate and not (0<=baseline<=1 and 0<=current<=1):raise ValueError('rates must be fractions between 0 and 1')
        return {'baseline':baseline,'current':current,'absolute_change':current-baseline,'relative_change':ratio(current-baseline,baseline) if baseline>0 else None,'percentage_point_change':(current-baseline)*100 if rate else None,'warning':'Relative change undefined for zero or negative baseline here. Confirm comparable definition and population. No causal inference.'}
    raise ValueError('unknown mode')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['outcomes','unit-economics','metric-change']);a=p.parse_args()
    try:
        d=json.load(sys.stdin,parse_float=Decimal)
        with localcontext() as ctx:ctx.prec=28;result=fmt(calculate(a.mode,d))
        print(json.dumps(result,indent=2));return 0
    except (ValueError,KeyError,TypeError,ArithmeticError) as e:print(f'Invalid input: {e}',file=sys.stderr);return 1
if __name__=='__main__':sys.exit(main())

"""Prepare an idealized, weather-conditioned candidate. Not a historical prediction."""
import argparse
import copy
import csv
import hashlib
import json
from pathlib import Path
import re
import shutil


def change(text,name,value):
    return re.sub(r'(?m)^(\s*'+re.escape(name)+r'\s*=)[^!\n]*',lambda m:m.group(1)+' '+str(value)+', ',text)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--shared',type=Path,required=True);p.add_argument('--candidate',required=True);p.add_argument('--objective',choices=['half','two_thirds','largest','fastest','compute'],required=True);p.add_argument('--variant',type=int,choices=[0,1],required=True);a=p.parse_args()
    root=Path(__file__).resolve().parents[1];engine=root/'.local/engine';shared=json.loads(a.shared.read_text())
    if shared['metadata']['vs']['units'] not in ('m/s','m s-1'):raise ValueError('Confirm wind-speed units before conversion')
    candidate=root/'.local/search-cases'/a.candidate
    if candidate.exists():raise FileExistsError('Preserve candidate inputs')
    candidate.mkdir(parents=True);base=json.loads((root/'config/native-case.json').read_text());case=copy.deepcopy(base)
    case['scenario_id']='explore-'+a.objective+'-'+str(a.variant);case['purpose']='native-smoke'
    weather_index=0 if a.objective=='compute' else a.variant
    wind=shared['values']['vs'][weather_index if a.objective in ('half','compute') else a.variant+1]
    moisture=6. if a.objective=='compute' else ([6.,10.][a.variant] if a.objective=='half' else [3.,6.][a.variant])
    relative='burnament-search/'+a.candidate
    # Native conventions and sampling decisions are documented in docs/optimization.md.
    # The engine resides in the local container; only generated case files are needed on the host.
    text=case['generated_inputs']['namelist.input'];text=change(text,'fire_num_ignitions',1);text=change(text,'fire_ignition_start_time1',0.0);text=change(text,'fire_ignition_end_time1',0.0)
    text=change(text,'fire_ignition_start_y1',1200.);text=change(text,'fire_ignition_end_y1',1200.);text=change(text,'fire_ignition_radius1',7.)
    if a.objective=='two_thirds':text=change(text,'fire_mountain_type',1 if a.variant else 0)
    if a.objective=='compute':text=change(text,'time_step_fract_num',[1,2][a.variant]);text=change(text,'time_step_fract_den',4)
    case['generated_inputs']['namelist.input']=text
    sounding=case['generated_inputs']['input_sounding'].splitlines();converted=[sounding[0]]
    for line in sounding[1:]:
        cols=line.split()
        if len(cols)>=5:cols[3]=str(wind);cols[4]='0.0';converted.append(' '.join(cols))
        elif line.strip():raise ValueError('Unexpected upstream sounding schema')
    case['generated_inputs']['input_sounding']='\n'.join(converted)+'\n'
    fire=case['generated_inputs']['namelist.fire'];case['generated_inputs']['namelist.fire']=change(fire,'fuelmc_g',moisture/100)
    # Shared receipts are generated inside the run, not requested from a different engine mount.
    case['generated_inputs']['commons-input-receipt.json']=json.dumps(shared['receipt'],indent=2)
    case['parameter_inventory']['coverage']='declared-only; not a complete effective inventory'
    case['data_coverage']='declared-only'
    receipt=candidate/'commons-input-receipt.json';receipt.write_text(json.dumps(shared['receipt'],indent=2)+'\n')
    case['exploration_receipt_sha256']=shared['receipt']['subset_sha256']
    case['exploration']=dict(objective=a.objective,variant=a.variant,wind_m_s=wind,moisture_percent=moisture,shared_input_sha256=hashlib.sha256(a.shared.read_bytes()).hexdigest(),officially_rankable=False)
    (candidate/'case.json').write_text(json.dumps(case,indent=2)+'\n');print(candidate/'case.json')


if __name__=='__main__':main()

"""Prepare a shortened upstream hill SFIRE smoke case; no geographic data downloaded."""
import argparse
import json
from pathlib import Path
import re


def prepare(engine,output):
    source=engine/'test/em_fire/hill'
    text=(source/'namelist.input').read_text()
    # Preserve the upstream ifire=1 SFIRE choice; small/hill_simple use another fire option.
    changes={'run_minutes':'0','run_seconds':'20','end_minute':'0, 0, 0','end_second':'20, 20, 20','history_interval_s':'10, 10, 10','fire_print_msg':'0'}
    for name,value in changes.items():text=re.sub(r'(?m)^(\s*'+name+r'\s*=)[^!\n]*',lambda m:m.group(1)+' '+value+', ',text)
    generated={'namelist.input':text,'namelist.fire':(source/'namelist.fire').read_text(),'input_sounding':(source/'input_sounding').read_text(),
               'run_case.py':"import subprocess\nsubprocess.run(['{engine_root}/main/ideal.exe'],check=True)\nsubprocess.run(['{engine_root}/main/wrf.exe'],check=True)\n"}
    # Count the declared numeric/bool namelist scalar values; not all effective defaults.
    entries=[]
    for name,value in re.findall(r'(?m)^\s*([a-zA-Z][a-zA-Z0-9_]*)\s*=([^!\n]*)',text):
        values=[v.strip() for v in value.split(',') if v.strip()]
        if values and all(re.fullmatch(r'[+-]?[0-9.eEdD+-]+|\.(?:true|false)\.',v,re.I) for v in values):entries.append(dict(name=name,dimensions=len(values),kind='fixed'))
    case=dict(schema_version='1.0.0',model_id='wrf-sfire',purpose='native-smoke',scenario_id='upstream-hill-sfire-shortened-20s',engine_commit='9801186f3ef8a500ec106aecfdcb051c4d1e38db',hardware_id='local-linux-arm64-container',argv=['/usr/bin/python3','{output}/run_case.py'],native_executables=['main/ideal.exe','main/wrf.exe'],cwd='{output}',generated_inputs=generated,expected_outputs=['wrfinput_d01','wrfout_d01*'],parameter_inventory=dict(coverage='declared-only; fuel table and effective defaults incomplete',entries=entries),data_coverage='declared-only',datasets=[dict(dataset_id='wrf-sfire-upstream-hill-case',version='9801186f3ef8a500ec106aecfdcb051c4d1e38db',role='model-input',files=['test/em_fire/hill/'+n for n in ['namelist.input','namelist.fire','input_sounding']])],environment={'OMP_NUM_THREADS':'1'})
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text(json.dumps(case,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--engine-root',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();prepare(a.engine_root,a.output)

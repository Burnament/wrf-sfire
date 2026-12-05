"""Run the model-owned pinned Linux smoke in an offline local container."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


def main():
    root=Path(__file__).resolve().parents[1]
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,required=True);parser.add_argument('--timeout',type=int,default=300);parser.add_argument('--case',type=Path,default=root/'config/native-case.json');a=parser.parse_args()
    output=a.output.resolve()
    if output.exists():parser.error('Choose a fresh output directory')
    if not output.is_relative_to(root/'results'):parser.error('Keep native output inside this model repository results/')
    if not 0<a.timeout<=3600:parser.error('Timeout must be 1–3600 seconds')
    admin=Path(os.environ.get('BURNAMENT_ADMIN_ROOT',str(root.parent/'administration-')))
    case=a.case.resolve();measure=admin/'automation/measure_native.py'
    if not case.is_relative_to(root):parser.error('Keep the reviewed case inside this model repository')
    if not case.is_file() or not measure.is_file():parser.error('Install the reviewed case and administration checkout')
    image='burnament-wrf-sfire:9801186'
    identity=subprocess.run(['docker','image','inspect',image,'--format','{{.Id}}'],capture_output=True,text=True,check=True).stdout.strip()
    output.parent.mkdir(parents=True,exist_ok=True)
    mounts=[]
    for source,target,readonly in [(case,'/case.json',True),(measure,'/measure.py',True),(output.parent,'/runs',False)]:
        if ',' in str(source):parser.error('Docker bind source paths cannot contain commas')
        mounts+=['--mount',f'type=bind,source={source},target={target}'+(',readonly' if readonly else '')]
    command=['docker','run','--rm','--pull','never','--network','none',*mounts,image,'python3','/measure.py','--case','/case.json','--engine-root','/engine','--output','/runs/'+output.name,'--timeout',str(a.timeout)]
    result=subprocess.run(command,check=False)
    if output.is_dir():
        report=output/'native-run.json'
        (output/'container-run.json').write_text(json.dumps(dict(schema_version='1.0.0',image=image,local_image_id=identity,network='none',exit_code=result.returncode,native_report_sha256=hashlib.sha256(report.read_bytes()).hexdigest() if report.exists() else None),indent=2)+'\n')
    return result.returncode


if __name__=='__main__':raise SystemExit(main())

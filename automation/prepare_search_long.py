"""Prepare a uniform 120-second cohort with small-domain, three-field history output."""
from pathlib import Path
import json,re
import xarray as xr
import argparse


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--sample",type=Path,required=True,help="Pinned native wrfout used to enumerate history fields");args=parser.parse_args()
    root=Path(__file__).resolve().parents[1];sample=args.sample
    with xr.open_dataset(sample,decode_times=False) as d:names=[n for n in d.data_vars if n not in ['Times','LFN','FIRE_AREA','XTIME']]
    # Explicit stream list is taken from this pinned engine's own output; unknown removals warn rather than alter physics.
    fields='\n'.join('-:h:0:'+','.join(names[i:i+8]) for i in range(0,len(names),8))+'\n'
    def change(text,name,value):return re.sub(r'(?m)^(\s*'+name+r'\s*=)[^!\n]*',lambda m:m.group(1)+' '+str(value)+', ',text)
    for objective in ['half','two_thirds','largest','fastest','compute']:
     for variant in [0,1]:
      key=f'{objective}-v{variant}';case=json.loads((root/'.local/search-cases'/key/'case.json').read_text());text=case['generated_inputs']['namelist.input']
      for name,value in [('run_seconds',120),('end_minute','2, 2, 2'),('end_second','0, 0, 0'),('history_interval_s','5, 5, 5'),('e_we','22, 22, 22'),('e_sn','22, 22, 22'),('e_vert','21, 21, 21'),('fire_ignition_start_x1',600.),('fire_ignition_end_x1',600.),('fire_ignition_start_y1',600.),('fire_ignition_end_y1',600.)]:text=change(text,name,value)
      text=text.replace('&time_control','&time_control\n iofields_filename = "history-fields.txt",\n ignore_iofields_warning = .false.,',1)
      case['generated_inputs']['namelist.input']=text;case['generated_inputs']['history-fields.txt']=fields
      case['scenario_id']+='-120s-small-domain';case['exploration']['protocol']='fixed-120s-6m-sfire-small-domain-v2'
      path=root/'.local/search-cases-120s-slim'/key/'case.json';path.parent.mkdir(parents=True,exist_ok=True)
      if path.exists():raise FileExistsError('Preserve prior cohort cases')
      path.write_text(json.dumps(case,indent=2)+'\n')


if __name__=="__main__":main()

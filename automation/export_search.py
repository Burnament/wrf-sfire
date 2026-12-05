"""Export native exploration geometry without claiming tournament eligibility."""
import argparse
import csv
import importlib.util
import json
from pathlib import Path
import re
import numpy as np
import rasterio
from rasterio.transform import from_origin


def main():
    root=Path(__file__).resolve().parents[1];p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
    module=root.parent/'administration-/automation/probe_geometry.py';spec=importlib.util.spec_from_file_location('geometry_export',module);g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
    run=a.run.resolve();candidate=run.name;limitations=['Weather-conditioned idealized/sample case; not a historical reconstruction.','Effective parameter/data inventories and scientific review remain incomplete.']
    import xarray as xr
    source=next(run.glob('wrfout*'))
    with xr.open_dataset(source,decode_times=False) as d:
        value=d['LFN'].values;stamps=d['Times'].values.tolist();times=[int(str(s.decode() if isinstance(s,bytes) else s)[11:13])*3600+int(str(s.decode() if isinstance(s,bytes) else s)[14:16])*60+int(str(s.decode() if isinstance(s,bytes) else s)[17:19]) for s in stamps]
        text=(run/'namelist.input').read_text();refine=int(re.search(r'(?m)^\s*sr_x\s*=\s*(\d+)',text).group(1));cell=float(d.attrs['DX'])/refine
        transform=from_origin(0,value.shape[1]*cell,cell,cell)
    # Zero-valued uninitialized/ghost strips must never be interpreted as burned area.
    masks=[np.asarray(v<0) for v in value];sources=[source];crs=dict(kind='local-cartesian',units='metre',not_georeferenced=True)
    limitations+=['Short idealized demonstration: centre-inclusion masks require an adequate sampled scaling range.','Strict negative LFN excludes zero-valued ghost cells; fractional FIRE_AREA is a different observation operator.','Local idealized coordinates are not assigned an invented EPSG code.']
    g.export(masks,times,transform,crs,run,a.output,root.name,candidate,sources,limitations)


if __name__=='__main__':main()

<div class="eyebrow">BURNAMENT / WRF-SFIRE</div>

# WRF-SFIRE

**Coupled atmosphere–fire model.** WRF-SFIRE couples the Weather Research and Forecasting atmospheric model with the SFIRE surface fire-spread module. The 2011 description by Mandel, Beezley and Kochanski establishes the coupled model and its numerical structure.

[Model guide](model.md){ .md-button .md-button--primary }
[Research & citations](literature.md){ .md-button }

## How this model works

SFIRE advances a level-set fire front using semi-empirical spread relationships. WRF supplies near-surface winds; fuel consumption supplies heat and moisture fluxes back to the atmosphere.

**Comparison context.** Atmospheric initialization, nesting, spin-up and fire-grid resolution are part of the experiment. The development WRF-SFIRE branch and WRF-distributed WRF-Fire are related implementations with different feature histories.

[Upstream documentation and software](model.md#authoritative-starting-points)

!!! info "Integration status · shared tools ready"
    This is the Burnament model integration repository, separate from upstream
    WRF-SFIRE. A pinned native/component smoke has executed locally; see [native setup](native.md). Historical benchmark adaptation and validation remain pending. The example below
    uses synthetic polygons and does not measure WRF-SFIRE skill.

[Run the contract example](getting-started.md) · [Read the shared contract](contract.md)

## From inputs to comparison

<div class="grid cards" markdown>

- **Discover & record**

    Stream or subset input assets. Preserve sources, licenses, citations and exact checksums.

- **Run & reproduce**

    Capture parameters, seed, code commit, container digest and execution environment.

- **Measure & inspect**

    Validate polygon snapshots, calculate area and perimeter, and retain QA with each run.

- **Connect & compare**

    Publish immutable bundles to a shared lake. Join standardized rows across model repositories.

</div>

## Synthetic interchange demonstration

The demonstration grows a square from 100 to 300 metres on a side. Its area increases
from 10,000 to 90,000 m² while its perimeter increases from 400 to 1,200 m.

![Synthetic perimeter versus area: three square snapshots with increasing area and perimeter.](assets/perimeter-area.svg)

[Inspect the example and QA](examples.md)

## What every model contributes

A model adapter supplies elapsed-time polygon snapshots in a declared projected CRS.
The shared layer produces comparable metrics and a provenance-preserving bundle.
The tournament analysis must also match scenario, observation time, resolution and
measurement conventions before drawing conclusions.

[Set up this model integration](getting-started.md) · [Data lake and operations](operations.md)

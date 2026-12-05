# WRF-SFIRE: model and integration guide

WRF-SFIRE couples the Weather Research and Forecasting atmospheric model with the SFIRE surface fire-spread module. The 2011 description by Mandel, Beezley and Kochanski establishes the coupled model and its numerical structure.

## Formulation and scientific context

SFIRE advances a level-set fire front using semi-empirical spread relationships. WRF supplies near-surface winds; fuel consumption supplies heat and moisture fluxes back to the atmosphere.

The bibliography traces the WRF, spread-law and coupled-fire foundations. Descendant work spans fuel moisture, data assimilation and smoke; these capabilities must be tied to the selected code and configuration.

## Inputs and outputs

**Inputs.** WRF domains and atmospheric initial/boundary conditions; terrain and land use; refined fire-grid fuels and moisture; ignition; nesting, coupling and time-step settings.

**Outputs.** Atmospheric histories, fire arrival fields and fire-grid diagnostics. Preserve nested-grid geolocation and model time when deriving perimeter snapshots.

## Scope and limitations

Atmospheric initialization, nesting, spin-up and fire-grid resolution are part of the experiment. The development WRF-SFIRE branch and WRF-distributed WRF-Fire are related implementations with different feature histories.

Published evaluation belongs to the scenario, implementation and observations tested.
The synthetic square example in this repository checks interchange mechanics; it is
not a WRF-SFIRE simulation or a measure of predictive accuracy.

## Obtain and verify the engine

Use OpenWFM’s WRF-SFIRE source and instructions. Pin WRF-SFIRE and preprocessing components, record compiler/MPI/NetCDF dependencies and run a documented idealized coupled case before a real-weather scenario.

**Access and rights.** Review the licenses of the pinned WRF-SFIRE source, WRF and preprocessing dependencies. Atmospheric and fuel datasets have separate terms; public model access does not clear those inputs.

These are upstream setup requirements, not an automated installation supplied here.
Keep the simulator separate from the shared Python contract package. The baseline
container currently runs contract tools only.

## Burnament adapter boundary

Use `wrf-sfire` as the `model_id` in a genuine WRF-SFIRE run manifest. Keep
`model_id: synthetic` in the shared example so that a fixture cannot be mistaken for
model evidence. Record the engine version/commit, executable checksum, complete
configuration, hardware, runtime and input provenance for real runs.

1. Prepare the native inputs described above; retain source, access method, format,
   license, required citations, units and checksums. No model data is downloaded by
   this documentation update.
2. Run a documented upstream reference case and preserve its logs before adapting
   a tournament scenario. Record numerical resolution and any configuration changes.
3. Convert the native output to cumulative burned-area polygons at the requested
   elapsed seconds. Declare CRS, no-data handling, threshold, holes and boundary
   clipping. Never substitute an intensity or probability map for burned area.
4. Validate the resulting manifest and polygons with the [shared contract](contract.md),
   then return a provenance-preserving bundle through [coordination](coordination.md).

**Current implementation:** shared validation, polygon normalization and request/return
handling exist. A native/component smoke now runs locally; see [native setup](native.md). An end-to-end historical benchmark adapter and scientific validation remain pending.

The template also carried an [ELMFIRE historical importer](elmfire-import.md).
It is retained as inherited tooling and is not a native adapter for this model.

## Authoritative starting points

- [WRF-SFIRE upstream](https://github.com/openwfm/WRF-SFIRE)
- [OpenWFM context](https://wiki.openwfm.org/wiki/WRF-Fire)
- [2011 model description](https://doi.org/10.5194/gmd-4-591-2011)

[References and citing literature](literature.md) record the seed publications and
the scope of the citation search. Sources reviewed on 2026-12-04.

## Native setup update — 2026-12-05

A pinned Linux build and shortened upstream hill SFIRE smoke now execute locally. See [native execution](native.md) for the source, container recipe, receipts and remaining historic-adapter/validation gaps.

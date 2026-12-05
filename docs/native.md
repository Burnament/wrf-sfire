# Native execution and resource reporting

Current setup: **native-smoke-verified**. Public Linux ARM64 build and shortened upstream hill SFIRE (`ifire=1`) case completed 20 simulated seconds with `SUCCESS COMPLETE WRF`.

```sh
python automation/run_native.py --status
```
When a reviewed case and engine are available:

```sh
python automation/run_native.py --engine-root /path/to/pinned-engine --output results/native-001
```

The model-owned entry point uses administration's reviewed `automation/measure_native.py`
(`BURNAMENT_ADMIN_ROOT` can select that checkout). It records engine/executable/input
identities, wall and local process-tree CPU seconds, peak process RSS, declared
parameter dimensions and logical dataset/version counts. It preserves nonzero exits,
timeouts and missing expected outputs. Unknown effective defaults, GPU/remote costs,
training/preparation costs and transferred bytes remain unknown. Staged input size is
not the same as network transfer. Native runs are local ignored artifacts.

A successful smoke run does not establish model accuracy, a historical reconstruction
or eligibility for a leaderboard. `wrf-sfire` remains unranked until native outputs are
converted with a reviewed observation operator, accepted by administration and scored
on a locked matched analytics campaign. Smoke cases are different workloads and
must not be ranked against each other by their raw timing.

Report a reviewed run's `accounting` under `manifest.parameters.accounting` before
normalization/receipt creation; never alter an accepted bundle. The
[analytics accounting policy](https://burnament.github.io/analytics/efficiency/)
defines separate simplicity, compute, data and predictive skill-yield boards.
Declared-only command-line/namelist inventories cannot earn an effective-parameter
rank. Review and complete the defaults/learned-parameter inventory first.

Use [data_supply](https://burnament.github.io/data_supply/) for bounded common
inputs and source receipts. Keep future FIRED geometry and completed-fire VASE
properties in evaluation, apart from predictive inputs.

The public/official build needs a compatible platform, native configuration and a small verified case before this entry point can execute it. Readiness stays incomplete; no invented native outputs or parameter counts are supplied.

## Reproduce the verified Linux case

Build locally with `docker build -t burnament-wrf-sfire:9801186 containers/native`. The recipe pins source commit `9801186f3ef8a500ec106aecfdcb051c4d1e38db`, initializes the NoahMP submodule, configures GNU serial/classic NetCDF, and links `netcdff`/`netcdf` explicitly. Ubuntu's split library layout was not detected by the upstream configure step; the explicit link flags fixed it. The build checks both `ideal.exe` and `wrf.exe` rather than trusting the compiler script's exit status.

Run `python automation/run_native_container.py --output results/NEW-ID`. This model-owned entry uses administration's measured runner inside the image, disables networking, hashes both native executables, and preserves a separate container ID/run receipt. Do not count the Docker client CPU as model CPU. The reported workload includes ideal initialization and simulation; it is not comparable with inference-only historical entries. `automation/prepare_smoke.py` regenerates the reviewed case from a pinned source checkout; it shortens the upstream hill case without changing its SFIRE selection. Other upstream examples use a different `ifire` option and must not be mislabeled.

The [sanitized native receipt](https://github.com/Burnament/wrf-sfire/blob/main/evidence/native-smoke.json) is unranked. Parameter counts cover declared namelist values, not every fuel-table scalar or default. This is an idealized smoke, not a historical prediction, scientific validation or benchmark-ready adapter. Review root and component terms before redistributing the image.

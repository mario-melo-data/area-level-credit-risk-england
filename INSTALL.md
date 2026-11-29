# Installation

## Recommended: the exact recorded environment

`env/environment_freeze.yml` records, version by version, the environment in which every result in this repository was produced (Windows, Python 3.11.15).

1. Install Miniconda or Anaconda.
2. From the repository root, create the environment:
   ```
   conda env create -f env/environment_freeze.yml
   ```
3. Activate it:
   ```
   conda activate ccj-env
   ```
4. Register it as a Jupyter kernel:
   ```
   python -m ipykernel install --user --name ccj-env --display-name "Python (ccj-env)"
   ```
5. Check the installation. This completes silently on success:
   ```
   python -c "import pandas, sklearn, xgboost, lightgbm, shap, dice_ml, libpysal, esda"
   ```

The freeze includes Windows build strings. On another operating system, where those exact builds are unavailable, use the route below.

## Other operating systems: the same versions with pip

This is the route used for the reproducibility check in `docs/REPRODUCIBILITY.md`.

1. Create and activate an isolated Python 3.11 environment, either with venv:
   ```
   python3.11 -m venv ccj-env
   source ccj-env/bin/activate
   ```
   or with conda:
   ```
   conda create -n ccj-env python=3.11
   conda activate ccj-env
   ```
2. Install the main packages at the versions in the freeze:
   ```
   pip install numpy==2.4.6 pandas==3.0.3 scikit-learn==1.9.0 xgboost==3.2.0 lightgbm==4.6.0 shap==0.51.0 dice-ml==0.12 libpysal==4.14.1 esda==2.9.0 scipy==1.17.1 matplotlib==3.11.0 pyarrow==25.0.0 openpyxl==3.1.5 threadpoolctl==3.6.0 jupyter ipykernel
   ```
3. Register the kernel and check the installation as in steps 4 and 5 above.

## Portable fallback

`env/environment.yml` lists the direct dependencies without versions. It builds a working environment, but later package versions may change results in the last decimal places.

```
conda env create -f env/environment.yml
```

## About `env/pip_freeze.txt`

`env/pip_freeze.txt` is an archival record of the pip view of the recorded environment. Many of its lines point to conda build folders on the machines that built the packages, so it is not an installable requirements file. Use the freeze or the pip route above instead.

## Troubleshooting: OpenMP warning

In the recorded Windows run, nb08 printed a `threadpoolctl` warning that Intel OpenMP (`libiomp`) and LLVM OpenMP (`libomp`) were loaded at the same time. The recorded environment contains both MKL, which uses Intel OpenMP, and `llvm-openmp`. The warning is kept in the notebook output as recorded; the notebook completed and every check passed. The Linux pip run in `docs/REPRODUCIBILITY.md` did not show the warning. If a run stops responding at this point, the pip route above is the alternative.

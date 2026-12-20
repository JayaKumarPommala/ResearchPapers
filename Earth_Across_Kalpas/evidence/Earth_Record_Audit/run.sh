set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python scan.py
python shared.py
python align.py
python stress.py
python losses.py
python compare.py
python draw.py

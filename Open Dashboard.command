#!/bin/zsh
cd "$(dirname "$0")" || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
exec /opt/anaconda3/bin/python -m streamlit run app.py --server.address=127.0.0.1 --server.headless=false

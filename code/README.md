# Programs for main.tex (run from the directory containing main.tex)

    python3 code/check_insertion.py                         # Remark 3.3, writes to stdout (data/insertion_check.txt)
    python3 code/check_insertion_random.py 200000 20261209  # Remark 3.3 (data/insertion_check_random.txt)
    g++ -O3 -std=c++17 code/torus.cpp -o /tmp/torus          # Remark 5.2
    python3 code/run_tori.py /tmp/torus                      # writes data/torus_d*_L*.tsv and data/resource_*.txt
    python3 code/summarise_tori.py > data/torus_summary.tsv
    python3 code/constants.py > data/constants.txt           # Remark 5.2, C_d and ratios to the bound

torus.cpp, torus_geometry.hpp, run_tori.py, summarise_tori.py and check_insertion.py
are from the research files (F0081/code); check_insertion.py was changed only to run on
Python < 3.10. The four torus jobs reproduce the archived tables byte for byte.

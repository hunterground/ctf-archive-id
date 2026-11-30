#!/usr/bin/env python3
import sys

sys.stdout.reconfigure(line_buffering=True)

print("What is the secret flag?")

try:
    jawaban = input("your input: ").strip()
    
    if jawaban == "COMPFEST17{cr4sh1ng_1nt0_th3_v0001d_b00m_boOm_B00M!!_b51a77934b}":
        print("\nCorrect! This is your flag: COMPFEST18{m44f_p4k41_s04l_qu41s_t4hun_l4lu_t4p1_s04lny4_s3ru_k4n_h3h3_COMPFEST17{cr4sh1ng_1nt0_th3_v0001d_b00m_boOm_B00M!!_b51a77934b}}")
    else:
        print("\nWrong!")
except EOFError:
    pass
except Exception as e:
    print("ERROR")
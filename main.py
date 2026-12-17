"""CLI Python penghitung skor kuis: nilai, persen, dan predikat dari jawaban benar."""
import argparse
def skor(benar,total):
    if total<=0: raise ValueError("total soal harus positif")
    nilai=benar/total*100
    predikat="A" if nilai>=85 else "B" if nilai>=70 else "C" if nilai>=55 else "D" if nilai>=40 else "E"
    return nilai,predikat
def main():
    p=argparse.ArgumentParser(description="Skor kuis"); p.add_argument("benar",type=int); p.add_argument("total",type=int); a=p.parse_args()
    nilai,predikat=skor(a.benar,a.total); print(f"Nilai: {nilai:.1f} (predikat {predikat})")
if __name__=="__main__": main()

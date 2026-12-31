"""Da SVG a pixel e ritorno, con le luci di sempre (T-041): le funzioni di `T-077-febbraio/piani_festa.py`, che pero' scrivono in t089."""
import os, sys
sys.dont_write_bytecode = True
T = "/Volumes/SSD/Temp/NEAT/t089/"; sys.path[:0] = [T + "t077", "/Volumes/SSD/Temp/NEAT/t077/sorgenti", "/Volumes/SSD/Temp/NEAT/t077/sorgenti/ios/docs/design/T-041-mondo"]
import piani_festa as PF
PF.T = T; os.makedirs(T + "lavoro", exist_ok=True); os.makedirs(T + "parigi", exist_ok=True)
rendi, accendi, sopra = PF.rendi, PF.accendi, PF.sopra
def scrivi(a, nome, dest=T + "parigi/"): PF.scrivi(a, nome, dest)

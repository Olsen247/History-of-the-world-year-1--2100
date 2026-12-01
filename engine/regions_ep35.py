import pickle, sys, os, regions2 as R
# run one group per process (python3 regions_ep35.py 0|1|2|3) – several in one process can run out of memory
OUT = "/home/claude/shortgen/regions_ep35_hd.pkl"
G = int(sys.argv[1]) if len(sys.argv) > 1 else -1
regs = pickle.load(open(OUT, "rb")) if os.path.exists(OUT) and G > 0 else {}
def grp(a, b, specs):
    R._mc.clear(); R.build(a, b, specs, None, merge=regs)
import world_data_1991 as A, world_data_1993eu as U, world_data_1997eu as F, world_data_2004eu as Gm, world_data_2010 as W, world_data_2026 as Z
EU = (80, 140, 240)
# the European Union's blue spreads out from Brussels (1 Nov 1993)
if G in (-1, 0): grp(A, U, [dict(key="eu12_gain", empire="EUROPEAN UNION", origin=(4.35, 50.85), color=EU, src="U")])
# Hong Kong takes China's colour (1 Jul 1997)
if G in (-1, 1): grp(A, F, [dict(key="hk_gain", empire="HONG KONG", origin=(114.1, 22.55), color=(205, 60, 60), src="F")])
# ten new members join (1 May 2004), spreading east from Germany/Austria
if G in (-1, 2): grp(F, Gm, [dict(key="eu04_gain", empire="EUROPEAN UNION", origin=(14.5, 50.5), color=EU, src="G")])
# South Sudan's colour spreads out from Juba (9 Jul 2011)
if G in (-1, 3): grp(W, Z, [dict(key="ss_gain", empire="SOUTH SUDAN", origin=(31.6, 4.85), color=(95, 170, 120), src="B")])
pickle.dump(regs, open(OUT, "wb")); print(list(regs))

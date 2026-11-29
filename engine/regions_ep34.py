import pickle, sys, os, regions2 as R
# run one group per process (python3 regions_ep34.py 0|1|2|3) – several in one process can run out of memory
OUT = "/home/claude/shortgen/regions_ep34_hd.pkl"
G = int(sys.argv[1]) if len(sys.argv) > 1 else -1
regs = pickle.load(open(OUT, "rb")) if os.path.exists(OUT) and G > 0 else {}
def grp(a, b, specs):
    R._mc.clear(); R.build(a, b, specs, None, merge=regs)
import world_data_1989 as M, world_data_1990k as K, world_data_1991a as F, world_data_1991 as B
KUWAIT = [(46.3, 28.4), (48.7, 28.4), (48.7, 30.25), (46.3, 30.25)]
EASTG = [(9.9, 50.1), (15.3, 50.1), (15.3, 54.9), (9.9, 54.9)]
# Iraq's colour floods Kuwait from the north (2 Aug 1990); Germany's colour spreads east over the former GDR (3 Oct 1990)
if G in (-1, 0): grp(M, K, [dict(key="kw_gain", empire="IRAQ", origin=(47.6, 30.15), color=(160, 140, 90), src="K", clip=KUWAIT),
                           dict(key="ger_gain", empire="GERMANY", origin=(10.6, 52.0), color=(225, 205, 110), src="K", clip=EASTG)])
# Iraq's hold on Kuwait shatters (Feb 1991)
if G in (-1, 1): grp(F, K, [dict(key="kw_loss", empire="IRAQ", origin=(47.9, 29.3), color=(160, 140, 90), mode="shatter", clip=KUWAIT)])
# the Soviet Union shatters into 15 states (Dec 1991)
if G in (-1, 2): grp(B, F, [dict(key="ussr_loss", empire="SOVIET UNION", origin=(37.6, 55.75), color=(130, 175, 95), mode="shatter")])
pickle.dump(regs, open(OUT, "wb")); print(list(regs))

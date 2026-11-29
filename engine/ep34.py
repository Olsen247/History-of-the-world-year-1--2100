"""Episode 34 – Year 1991: the Soviet Union falls; the Gulf War (rewinds to 1975).
Soviet invasion of Afghanistan 24-27 Dec 1979 (tank columns from Termez/Kushka, airborne troops into Kabul); last troops leave
15 Feb 1989 (about 9 years 2 months). Iraq invades Iran 22 Sep 1980 (Khuzestan, Khorramshahr); war ends 20 Aug 1988 – trench
lines, Iranian human-wave attacks, Iraqi chemical weapons (Halabja 16 Mar 1988), hundreds of thousands dead.
Gorbachev General Secretary 11 Mar 1985; glasnost/perestroika official programme 1986-87. Chernobyl reactor 4 explodes
26 Apr 1986; fallout detected at Forsmark (Sweden) 28 Apr; heavy fallout in parts of Norway. Poland's partly free elections
4 Jun 1989: Solidarity (led by Lech Walesa) wins 160 of 161 contestable Sejm seats and 99 of 100 Senate seats.
Berlin Wall opens 9 Nov 1989; Velvet Revolution 17 Nov - 29 Dec; Romanian revolution 16-25 Dec 1989.
Iraq invades Kuwait 2 Aug 1990; German reunification 3 Oct 1990. Desert Storm: air campaign from 17 Jan 1991 (F-117 stealth
jets, laser-guided bombs, Tomahawks; about 35 coalition nations), ground war 24-28 Feb ("left hook" through the desert,
about 100 hours); Iraqi troops set over 600 Kuwaiti oil wells on fire. Coup 19-21 Aug 1991 (Gorbachev isolated at his dacha
at Foros, Crimea; Yeltsin on a tank outside the White House on 19 Aug). Gorbachev resigns 25 Dec 1991, the Soviet flag is
lowered over the Kremlin that evening; 15 independent states (the Baltic states recognised in Sept 1991)."""
import sys, math
from PIL import Image
import hist_engine3 as E
from hist_engine3 import put, pr, eback, lerp, glow_text, GOLD, WHITE
import fx as FX
FX.set_year(1985)
import world_data_1975 as A_, world_data_1989 as M_, world_data_1991a as F_, world_data_1991 as B_
import world_peoples as WP

S = eval(open("/home/claude/shortgen/vo_ep34/spans.txt").read())
s = [a for a, b in S]; en = [b for a, b in S]
DUR = round(en[-1] + 1.1, 2)
KABUL = (69.17, 34.53); TERMEZ = (67.28, 37.22); KUSHKA = (62.3, 35.28); BAGHDAD = (44.37, 33.31); BASRA = (47.78, 30.51)
KHORR = (48.18, 30.44); TEHRAN = (51.39, 35.69); HALABJA = (45.98, 35.18); MOSCOW = (37.62, 55.75); CHERN = (30.10, 51.39)
FORSMARK = (18.17, 60.37); GDANSK = (18.65, 54.35); WARSAW = (21.01, 52.23); BERLIN = (13.40, 52.52); PRAGUE = (14.42, 50.08)
BUCH = (26.10, 44.43); KUWC = (47.98, 29.37); RIYADH = (46.7, 24.7); DHAHRAN = (50.1, 26.29); GULF = (50.6, 27.4)
WHITEH = (37.58, 55.754); TRONDHEIM = (10.4, 63.4)
shots = [(62.0, 54.0, 2950), (60.0, 45.0, 2950), (67.6, 33.4, 520), (47.0, 33.0, 560), (37.6, 55.6, 640), (21.0, 57.5, 1250),
         (67.8, 33.8, 560), (13.4, 52.5, 300), (47.6, 29.8, 420), (46.6, 30.8, 820), (36.0, 51.0, 1150), (52.0, 53.0, 2950),
         (60.0, 45.0, 2950)]
ZOOM = {6: (s[6] + 3.1, (19.6, 51.0, 560)), 7: (s[7] + 3.3, (19.5, 48.5, 1050)), 8: (s[8] + 3.5, (11.6, 51.4, 600))}
endshot = list(shots)
for i, (t, sh) in ZOOM.items(): endshot[i] = sh
keys = [(0.0, *shots[0]), (s[0] + 5.5, 63.0, 53.0, 2800)]
for i in range(1, len(shots)):
    a, b = endshot[i - 1], shots[i]
    if i >= 2 and (abs(a[0] - b[0]) > 25 or abs(a[1] - b[1]) > 20):     # long jumps: pull out, then drop in
        keys += [(s[i] - 0.85, *a), (s[i] - 0.2, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 2000), (s[i] + 0.6, *b)]
        continue
    keys.append((s[i] - 0.85, *a))
    keys.append((s[i] + 0.35, *b))
keys.append((DUR, *shots[-1]))
for i, (t, sh) in ZOOM.items():       # mid-line jumps: pull out a little, then drop in
    a = shots[i]
    keys += [(t - 0.8, *a), (t - 0.35, (a[0] + sh[0]) / 2, (a[1] + sh[1]) / 2, 1700 if abs(a[0] - sh[0]) > 20 else 900), (t + 0.2, *sh)]
keys = sorted(keys, key=lambda k: k[0])

SWM = (s[4] - 0.7, s[4] - 0.25)          # 1975 -> 1989 map while flying from Iran to Moscow
SWK = (s[9] - 0.75, s[9] - 0.3)          # 1989 -> late-1990 map while pulling out from Germany to the Gulf
SWF = (en[9] + 0.05, s[10] - 0.2)        # late-1990 -> 1991a map (Kuwait free) while flying to Moscow
SWB = (s[11] + 4.6, s[11] + 5.0)         # 1991a -> end-1991 map after the Soviet Union shatters
SH = lambda key, a, b, org, under, src, until: dict(key=key, t0=a, t1=b, mode="shatter", origin=org, under=under, piece_src=src, until=until)
reveals = [SH("ussr_loss", 0.0, 4.6, MOSCOW, "B", "F", en[0] + 0.2),
           dict(key="kw_gain", t0=s[8] + 0.6, t1=s[8] + 2.4, until=SWK[1] + 0.1),
           dict(key="ger_gain", t0=s[8] + 4.0, t1=s[8] + 6.3, until=SWK[1] + 0.1),
           SH("kw_loss", s[9] + 5.4, s[9] + 7.6, (47.9, 29.3), "F", "K", SWF[1] + 0.1),
           SH("ussr_loss", s[11] + 1.0, s[11] + 4.6, MOSCOW, "B", "F", SWB[1] + 0.1)]

ev = lambda txt, pos, a, b, col=GOLD: dict(text=txt, pos=pos, kind="event", t_in=a, t_out=b, color=col)
lb = lambda txt, pos, a, b, col, kind="mid": dict(text=txt, pos=pos, kind=kind, t_in=a, t_out=b, color=col)
CYN = (110, 200, 230); WT = (240, 230, 200); RRED = (232, 64, 72); SOVC = (150, 200, 110); IRQ = (205, 185, 130); IRN = (120, 190, 215)
RUS = (140, 205, 175); GERC = (240, 220, 130)
labels = [
    # hook: the USSR breaks apart
    lb("SOVIET UNION", (75.0, 60.0), 0.3, 2.6, SOVC, kind="emp"),
    lb("RUSSIA", (95.0, 62.0), 3.4, en[0] + 0.2, RUS, kind="emp"), lb("UKRAINE", (31.5, 49.0), 3.8, en[0] + 0.2, (245, 150, 90)),
    lb("KAZAKHSTAN", (67.0, 48.0), 4.0, en[0] + 0.2, CYN), lb("BELARUS", (28.0, 53.6), 4.2, en[0] + 0.2, (190, 160, 225), kind="small"),
    # Afghanistan 1979
    lb("SOVIET UNION", (64.5, 39.6), s[2] + 0.4, en[2] + 0.2, SOVC), lb("AFGHANISTAN", (66.0, 33.3), s[2] + 0.4, en[2] + 0.2, (200, 180, 230)),
    ev("KABUL", (KABUL[0], KABUL[1] - 0.55), s[2] + 2.2, en[2] + 0.2),
    # Iran-Iraq war
    lb("IRAQ", (43.3, 33.0), s[3] + 0.4, en[3] + 0.2, IRQ), lb("IRAN", (50.5, 33.4), s[3] + 0.4, en[3] + 0.2, IRN),
    ev("BASRA", (BASRA[0] - 0.6, BASRA[1] - 0.5), s[3] + 1.6, en[3] + 0.2), ev("KHORRAMSHAHR", (KHORR[0] + 0.9, KHORR[1] - 0.45), s[3] + 1.4, en[3] + 0.2, RRED),
    ev("HALABJA", (HALABJA[0], HALABJA[1] + 0.45), s[3] + 4.2, en[3] + 0.2, RRED),
    # Gorbachev
    ev("MOSCOW", (MOSCOW[0] + 0.2, MOSCOW[1] - 1.1), s[4] + 0.4, en[4] + 0.2), lb("SOVIET UNION", (42.5, 57.8), s[4] + 0.4, en[4] + 0.2, SOVC),
    # Chernobyl
    ev("CHERNOBYL", (CHERN[0] + 1.0, CHERN[1] - 1.3), s[5] + 0.4, en[5] + 0.2, RRED), lb("SWEDEN", (15.5, 62.5), s[5] + 2.6, en[5] + 0.2, WT),
    lb("NORWAY", (9.0, 61.2), s[5] + 3.0, en[5] + 0.2, WT),
    # 1989: the Soviets leave; Poland
    ev("KABUL", (KABUL[0], KABUL[1] - 0.55), s[6] + 0.3, s[6] + 2.9), lb("AFGHANISTAN", (66.0, 33.5), s[6] + 0.3, s[6] + 2.9, (200, 180, 230)),
    lb("POLAND", (18.0, 51.0), s[6] + 3.4, en[6] + 0.2, (240, 140, 150)), ev("GDANSK", (GDANSK[0] - 0.2, GDANSK[1] + 0.5), s[6] + 3.6, en[6] + 0.2),
    ev("WARSAW", (WARSAW[0] + 0.3, WARSAW[1] - 0.55), s[6] + 3.8, en[6] + 0.2),
    # the Wall
    ev("BERLIN WALL", (BERLIN[0], BERLIN[1] + 0.3), s[7] + 0.3, s[7] + 3.0), lb("EAST GERMANY", (13.3, 51.9), s[7] + 0.4, s[7] + 3.0, WT, kind="small"),
    ev("PRAGUE", (PRAGUE[0], PRAGUE[1] - 0.8), s[7] + 3.8, en[7] + 0.2), ev("BUCHAREST", (BUCH[0], BUCH[1] - 0.9), s[7] + 4.2, en[7] + 0.2),
    lb("ROMANIA", (24.8, 46.1), s[7] + 3.8, en[7] + 0.2, (240, 215, 120), kind="small"),
    # Kuwait; Germany
    ev("KUWAIT", (KUWC[0] - 0.35, KUWC[1] - 0.6), s[8] + 0.4, s[8] + 3.1), lb("IRAQ", (46.4, 31.0), s[8] + 0.4, s[8] + 3.1, IRQ),
    lb("GERMANY", (10.4, 51.0), s[8] + 4.4, en[8] + 0.2, GERC, kind="emp"), ev("BERLIN", (BERLIN[0], BERLIN[1] + 0.55), s[8] + 4.0, en[8] + 0.2),
    # Desert Storm
    ev("BAGHDAD", (BAGHDAD[0], BAGHDAD[1] + 0.55), s[9] + 0.8, en[9] + 0.2), lb("SAUDI ARABIA", (45.0, 26.7), s[9] + 0.4, en[9] + 0.2, WT),
    ev("KUWAIT", (KUWC[0] + 1.4, KUWC[1] - 0.1), s[9] + 5.0, en[9] + 0.2), lb("IRAQ", (43.8, 31.6), s[9] + 0.4, en[9] + 0.2, IRQ, kind="small"),
    # the coup
    ev("MOSCOW", (MOSCOW[0], MOSCOW[1] + 0.75), s[10] + 0.3, en[10] + 0.2), ev("FOROS", (33.77, 43.65), s[10] + 0.5, s[10] + 2.9, RRED),
    # 25 December 1991
    ev("KREMLIN", (40.5, 58.8), s[11] + 0.3, en[11] + 0.2, RRED), lb("SOVIET UNION", (75.0, 60.0), s[11] + 0.3, s[11] + 2.2, SOVC, kind="emp"),
    lb("RUSSIA", (95.0, 62.0), s[11] + 4.0, en[11] + 0.2, RUS, kind="emp"), lb("UKRAINE", (31.5, 49.0), s[11] + 4.3, en[11] + 0.2, (245, 150, 90)),
    lb("KAZAKHSTAN", (67.0, 48.0), s[11] + 4.5, en[11] + 0.2, CYN), lb("UZBEKISTAN", (63.5, 41.6), s[11] + 4.7, en[11] + 0.2, (230, 200, 120), kind="small"),
]
labels += WP.labels(A_, 1975, s[1] + 0.8, SWM[0])
labels += WP.labels(M_, 1985, SWM[1], SWF[0])
labels += WP.labels(F_, 1991, SWF[1], s[12])

ticker = [(0, 1991), (s[1], 1991), (s[1] + 1.3, 1975)]
for i, y in ((2, 1979), (3, 1980), (4, 1985), (5, 1986), (6, 1989), (8, 1990), (9, 1991)):
    ticker += [(s[i], ticker[-1][1]), (s[i] + 0.5, y)]
ticker.append((DUR, 1991))
hd = lambda i, l1, l2, c2=RRED, **kw: dict(dict(t0=s[i] + 0.1, t1=en[i] + 0.2, l1=l1, l2=l2, c2=c2), **kw)
headings = [dict(t0=0.15, t1=en[0], l1="YEAR 1991", l2="THE SOVIET UNION FALLS", c2=GOLD),
            hd(1, "LET'S GO BACK TO", "YEAR 1975", GOLD), hd(2, "DECEMBER 1979", "INVASION OF AFGHANISTAN"),
            hd(3, "SEPTEMBER 1980", "SADDAM INVADES IRAN"), hd(4, "MARCH 1985", "GORBACHEV TAKES POWER", GOLD),
            hd(5, "26 APRIL 1986", "CHERNOBYL"), hd(6, "FEBRUARY 1989", "THE SOVIETS LEAVE", GOLD, t1=s[6] + 3.0),
            dict(t0=s[6] + 3.3, t1=en[6] + 0.2, l1="JUNE 1989", l2="SOLIDARITY WINS", c2=GOLD),
            hd(7, "9 NOVEMBER 1989", "THE WALL FALLS", GOLD), hd(8, "2 AUGUST 1990", "KUWAIT INVADED", t1=s[8] + 3.2),
            dict(t0=s[8] + 3.6, t1=en[8] + 0.2, l1="3 OCTOBER 1990", l2="GERMANY REUNITED", c2=GOLD),
            hd(9, "JANUARY 1991", "DESERT STORM", CYN), hd(10, "AUGUST 1991", "THE COUP FAILS"),
            hd(11, "25 DECEMBER 1991", "THE END OF THE USSR", GOLD)]

MR = lambda path, a, b, col, **kw: dict(type="march", path=path, t0=a, t1=b, color=col, **kw)
PP = lambda who, name, sub, a, b, x=780, y=1180: dict(type="person", who=who, name=name, sub=sub, t0=a, t1=b, screen=(x, y))
VH = lambda kind, path, a, b, **kw: dict(type="vehicle", kind=kind, path=path, t0=a, t1=b, **kw)
BM = lambda pos, t, sc=0.3: dict(type="boom", pos=pos, t0=t, swords=False, scale=sc)
GL = lambda pos, a, b, r=200, a0=40, a1=110: dict(type="glow", pos=pos, t0=a, t1=b, radius=r, a0=a0, a1=a1)
IC = lambda icon, pos, a, b, sc=0.5: dict(type="icon", icon=icon, pos=pos, t0=a, t1=b, scale=sc)
SOV = (120, 150, 90); MUJ = (150, 120, 80); IQC = (150, 130, 80); IRC = (70, 130, 160); USA = (190, 170, 120)
OILW = [(47.75, 28.95), (47.55, 29.1), (48.0, 29.0), (47.85, 29.6), (47.6, 28.75)]
fx = [
    # Afghanistan 1979: tank columns from Termez and Kushka, airborne troops into Kabul; mujahideen strike from the mountains
    VH("tank", [TERMEZ, (68.3, 36.4), (69.1, 35.4), (KABUL[0], KABUL[1] + 0.1)], s[2] + 0.6, s[2] + 3.6, until=en[2] + 0.2, scale=0.9),
    VH("tank", [KUSHKA, (62.2, 34.3), (63.5, 33.6)], s[2] + 0.8, s[2] + 3.4, until=en[2] + 0.2, scale=0.8),
    VH("plane", [(66.0, 39.5), (68.0, 37.0), KABUL], s[2] + 0.5, s[2] + 2.4, until=s[2] + 3.0),
    MR([(67.6, 37.0), (68.4, 36.2), (68.9, 35.5)], s[2] + 0.9, s[2] + 3.8, SOV, kind="afghantsy", soldiers=3, ships=False, until=en[2] + 0.2),
    *[MR(p, s[2] + 3.6 + 0.3 * k, en[2] - 0.2, MUJ, kind="mujahid", soldiers=3, ships=False, until=en[2] + 0.2)
      for k, p in enumerate([[(70.6, 35.6), (70.0, 35.2), (69.6, 34.9)], [(67.6, 34.0), (68.2, 34.3), (68.7, 34.5)]])],
    VH("helicopter", [KABUL, (69.6, 35.0), (70.2, 35.4)], s[2] + 4.0, en[2] - 0.2, until=en[2] + 0.2, scale=0.8),
    PP("brezhnev", "LEONID BREZHNEV", "SOVIET LEADER", s[2] + 0.4, en[2] + 0.2, x=780),
    # Iran-Iraq war: Iraqi armour crosses into Khuzestan; a front of trenches; Iranian human waves; poison gas
    dict(type="front", path0=[(48.75, 29.95), (47.75, 31.0), (46.9, 32.3), (45.9, 33.6), (45.5, 34.8)],
         path1=[(48.95, 30.5), (48.55, 31.35), (47.55, 32.55), (46.3, 33.8), (45.8, 35.0)],
         t_in=s[3] + 0.5, t_out=en[3] + 0.2, move0=s[3] + 0.8, move1=s[3] + 2.6,
         side_a=["rgb:160,140,90"], side_b=["rgb:60,130,160"], by_segment=True, rows=2),
    VH("tank", [(47.5, 30.9), (48.0, 30.65), (KHORR[0], KHORR[1] + 0.05)], s[3] + 0.7, s[3] + 2.6, until=en[3] + 0.2, scale=0.85),
    MR([(46.3, 32.6), (46.8, 32.5), (47.2, 32.4)], s[3] + 0.9, s[3] + 2.8, IQC, kind="iraqi80", soldiers=3, ships=False, until=en[3] + 0.2),
    *[MR(p, s[3] + 2.6 + 0.25 * k, s[3] + 4.6 + 0.25 * k, IRC, kind="iranian80", soldiers=4, ships=False, until=en[3] + 0.2)
      for k, p in enumerate([[(49.6, 31.2), (49.0, 31.0), (48.6, 30.9)], [(48.6, 32.9), (48.1, 32.7), (47.7, 32.5)]])],
    BM((48.2, 30.75), s[3] + 3.6, 0.22), BM((47.4, 32.0), s[3] + 4.0, 0.22),
    dict(type="gas", line=[(46.1, 35.0), (46.0, 35.3)], drift=(0.25, -0.1), t0=s[3] + 4.0, t1=en[3] - 0.2, until=en[3] + 0.2, color=(200, 215, 95), puffs=60, scale=1.1),
    PP("saddam", "SADDAM HUSSEIN", "PRESIDENT OF IRAQ", s[3] + 0.4, en[3] + 0.2, x=300),
    # Gorbachev in Moscow
    dict(type="cities", cities=[(MOSCOW[0], MOSCOW[1], 1.5), (30.3, 59.9, 1.1), (30.5, 50.45, 1.0), (27.55, 53.9, 0.8), (44.0, 56.3, 0.7), (49.1, 55.8, 0.7)],
         t0=s[4] + 0.3, t1=s[4] + 1.5, until=en[4] + 0.2),
    GL(MOSCOW, s[4] + 0.5, en[4] + 0.2, 60, 60, 160),
    PP("gorbachev", "MIKHAIL GORBACHEV", "SOVIET LEADER", s[4] + 0.4, en[4] + 0.2, x=780),
    # Chernobyl: the reactor explodes, the radioactive cloud drifts north-west over Sweden and Norway
    BM(CHERN, s[5] + 0.9, 0.32), GL(CHERN, s[5] + 0.9, en[5] + 0.2, 70, 80, 200),
    IC("radiation", (CHERN[0] + 0.2, CHERN[1] + 1.4), s[5] + 1.1, en[5], 0.55),
    dict(type="gas", line=[CHERN, (29.0, 52.6)], drift=(-17.0, 9.5), t0=s[5] + 1.2, t1=en[5] - 0.4, until=en[5] + 0.2, color=(215, 225, 120), puffs=140, scale=2.2),
    GL(FORSMARK, s[5] + 3.4, en[5] + 0.2, 45, 60, 170), GL(TRONDHEIM, s[5] + 4.4, en[5] + 0.2, 55, 60, 170),
    # 1989: the last Soviet troops cross back over the Amu Darya; Solidarity wins in Poland
    VH("tank", [(KABUL[0], KABUL[1] + 0.1), (69.1, 35.4), (68.3, 36.4), TERMEZ], s[6] + 0.3, s[6] + 2.8, until=s[6] + 3.0, scale=0.9),
    MR([(68.9, 35.5), (68.4, 36.2), (67.5, 37.1)], s[6] + 0.4, s[6] + 2.8, SOV, kind="afghantsy", soldiers=3, ships=False, until=s[6] + 3.0),
    GL(GDANSK, s[6] + 3.5, en[6] + 0.2, 40, 60, 170), GL(WARSAW, s[6] + 3.8, en[6] + 0.2, 50, 70, 190),
    PP("walesa", "LECH WAŁĘSA", "LEADER OF SOLIDARITY", s[6] + 3.4, en[6] + 0.2, x=780),
    # the Berlin Wall falls; communist rule crumbles in Czechoslovakia and Romania
    GL(BERLIN, s[7] + 0.4, s[7] + 3.1, 60, 90, 220), BM((13.38, 52.52), s[7] + 1.0, 0.18),
    GL(PRAGUE, s[7] + 3.8, en[7] + 0.2, 45, 70, 190), GL(BUCH, s[7] + 4.2, en[7] + 0.2, 45, 70, 190), GL((23.3, 42.7), s[7] + 4.6, en[7] + 0.2, 35, 50, 150),
    # Iraq invades Kuwait; Germany reunited
    VH("tank", [(47.2, 30.6), (47.6, 30.0), (KUWC[0] - 0.05, KUWC[1] + 0.05)], s[8] + 0.5, s[8] + 2.4, until=s[8] + 3.2, scale=0.9),
    MR([(47.0, 30.4), (47.4, 29.9), (47.75, 29.5)], s[8] + 0.6, s[8] + 2.6, IQC, kind="iraqi80", soldiers=3, ships=False, until=s[8] + 3.2),
    PP("saddam", "SADDAM HUSSEIN", "PRESIDENT OF IRAQ", s[8] + 0.4, s[8] + 3.2, x=300),
    GL(BERLIN, s[8] + 4.0, en[8] + 0.2, 45, 70, 200),
    PP("kohl", "HELMUT KOHL", "CHANCELLOR OF GERMANY", s[8] + 4.0, en[8] + 0.2, x=780),
    # Desert Storm: carriers in the Gulf, stealth jets and bombers on Baghdad, then the armoured "left hook" and the march into Kuwait
    VH("carrier", [GULF, (50.9, 27.2)], s[9] + 0.2, en[9], until=en[9] + 0.2, scale=0.8),
    *[VH("stealth", [(46.0 + 0.4 * k, 25.0), (45.4 + 0.2 * k, 29.5), (BAGHDAD[0] + 0.1 * k, BAGHDAD[1] - 0.1)], s[9] + 0.6 + 0.5 * k, s[9] + 3.0 + 0.5 * k,
         until=s[9] + 3.6 + 0.5 * k, scale=0.8) for k in range(2)],
    VH("jet", [GULF, (48.5, 29.8), (46.5, 31.5)], s[9] + 1.0, s[9] + 3.2, until=s[9] + 3.8),
    BM(BAGHDAD, s[9] + 3.1, 0.3), BM((BAGHDAD[0] + 0.25, BAGHDAD[1] - 0.15), s[9] + 3.6, 0.25), BM((46.0, 31.0), s[9] + 3.4, 0.22),
    VH("tank", [(43.8, 28.9), (44.4, 29.9), (45.6, 30.5), (46.8, 30.5), (47.5, 30.2)], s[9] + 4.6, s[9] + 7.2, until=en[9] + 0.2, scale=0.85),
    VH("tank", [(44.4, 28.7), (45.0, 29.7), (46.2, 30.2), (47.2, 30.0)], s[9] + 4.8, s[9] + 7.4, until=en[9] + 0.2, scale=0.75),
    MR([(47.6, 28.4), (47.75, 28.9), (47.95, 29.3)], s[9] + 5.0, s[9] + 7.4, USA, kind="gi91", soldiers=3, ships=False, until=en[9] + 0.2),
    *[IC("fire", p, s[9] + 5.6 + 0.2 * k, en[9] + 0.1, 0.32) for k, p in enumerate(OILW[:3])],
    PP("bush", "GEORGE H. W. BUSH", "PRESIDENT OF THE UNITED STATES", s[9] + 0.4, en[9] + 0.2, x=780),
    # the August coup: tanks roll into Moscow; Yeltsin climbs onto one outside the White House
    VH("tank", [(35.0, 54.4), (36.4, 55.2), (MOSCOW[0] - 0.05, MOSCOW[1])], s[10] + 0.4, s[10] + 2.6, until=en[10] + 0.2, scale=1.3),
    VH("tank", [(40.2, 54.6), (38.9, 55.3), (MOSCOW[0] + 0.05, MOSCOW[1] - 0.05)], s[10] + 0.7, s[10] + 2.9, until=en[10] + 0.2, scale=1.3),
    GL((33.77, 44.39), s[10] + 0.5, s[10] + 2.9, 40, 70, 190), GL(MOSCOW, s[10] + 2.6, en[10] + 0.2, 60, 80, 210),
    PP("gorbachev", "MIKHAIL GORBACHEV", "UNDER HOUSE ARREST IN CRIMEA", s[10] + 0.4, s[10] + 3.0, x=780),
    PP("yeltsin", "BORIS YELTSIN", "PRESIDENT OF RUSSIA", s[10] + 3.1, en[10] + 0.2, x=300),
    # 25 December 1991: Gorbachev resigns; the USSR shatters
    GL(MOSCOW, s[11] + 0.3, en[11] + 0.2, 120, 70, 200),
    PP("gorbachev", "MIKHAIL GORBACHEV", "RESIGNS ON 25 DECEMBER", s[11] + 0.3, s[11] + 4.0, x=780),
]
routes = []

def hook(fr, t): pass

def vig(t):
    if t < en[0] + 0.3 or t > s[12] + 0.2: return 1.0
    return 0.6

def outro(fr, t):
    t0 = s[12] + 0.3
    if t < t0: return
    lt = t - t0
    dim = Image.new("RGBA", (E.W, E.H), (2, 6, 14, int(205 * pr(lt, 0, 0.5)))); fr.paste(dim, (0, 0), dim)
    k = eback(pr(lt, 0, 0.35), 2.2)
    put(fr, glow_text("NEXT EPISODE", 56, WHITE), 540, 640, scale=min(k, 1.1), alpha=min(1, k * 2))
    k2 = eback(pr(lt, 0.3, 0.65), 2.4)
    put(fr, glow_text("YEAR 2026", 130, GOLD), 540, 790, scale=lerp(1.5, 1, k2) if k2 < 1 else k2, alpha=min(1, k2 * 2))
    put(fr, glow_text("THE WORLD TODAY", 44, WHITE), 540, 930, alpha=pr(lt, 0.8, 1.1))
    put(fr, glow_text("FOLLOW THE SERIES", 44, GOLD), 540, 1260, alpha=pr(lt, 1.3, 1.6))

CFG = dict(episode=34, dur=DUR, base_a="/home/claude/shortgen/hd_1975.png", base_b="/home/claude/shortgen/hd_1991.png",
           extra_bases=dict(M="/home/claude/shortgen/hd_1989.png", K="/home/claude/shortgen/hd_1990k.png", F="/home/claude/shortgen/hd_1991a.png"),
           regions="/home/claude/shortgen/regions_ep34_hd.pkl", keys=keys, routes=routes,
           base_switches=[(s[1], s[1] + 1.0, "B", "A"), (SWM[0], SWM[1], "A", "M"), (SWK[0], SWK[1], "M", "K"), (SWF[0], SWF[1], "K", "F"),
                          (SWB[0], SWB[1], "F", "B")],
           reveals=reveals, labels=labels, pins=[], cards=[], ticker=ticker, header_in=s[1], header_out=s[12] + 0.2,
           rewind=[(s[1], s[1] + 1.4)], hook=hook, outro=outro, headings=headings, emblems=[],
           vig_strength=vig, fx=fx, flashes=[(0.15, 0.35), (s[2] + 1.0, 0.2), (s[3] + 3.6, 0.2), (s[4] + 0.5, 0.2), (s[5] + 0.9, 0.3),
                                              (s[6] + 3.4, 0.2), (s[7] + 1.0, 0.25), (s[8] + 4.0, 0.2), (s[9] + 3.1, 0.2), (s[10] + 2.6, 0.2),
                                              (s[11] + 1.0, 0.3), (s[12] + 0.6, 0.25)])
E.setup(CFG)

if __name__ == "__main__":
    E.main(sys.argv)

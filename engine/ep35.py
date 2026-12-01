"""Episode 35 – Year 2026: the world today (rewinds to 1991). A neutral overview – no ongoing wars.
World population: 5.42 billion in 1991, about 8.30 billion in 2026 (UN WPP 2024); ITU 2025: about 6 billion people (74 %) online.
Maastricht Treaty in force 1 Nov 1993 (EU-12). Norway's referendum 28 Nov 1994: 52.2 % No (the first No was in 1972).
South Africa's first all-race election 26-29 Apr 1994; Nelson Mandela (prisoner 1962-1990) inaugurated 10 May 1994.
Hong Kong (British from 1841/42) handed to China 1 Jul 1997; the royal yacht Britannia sailed away that night.
Zarya, the first ISS module, launched on a Proton from Baikonur 20 Nov 1998; crews aboard without a break since 2 Nov 2000.
Euro notes and coins in 12 countries 1 Jan 2002. Ten countries join the EU 1 May 2004 (Austria, Finland, Sweden already 1995).
China passes Japan as the 2nd-largest economy (nominal GDP) in 2010. South Sudan independent 9 Jul 2011, the newest UN member.
UN "Day of Seven Billion" 31 Oct 2011. WHO declares COVID-19 a pandemic 11 Mar 2020; first vaccine approved (UK) 2 Dec 2020.
UN "Day of Eight Billion" 15 Nov 2022; India passes China as the most populous country end of April 2023 (UN DESA).
Artemis II: launch 1 Apr 2026 from Kennedy Space Center (Wiseman, Glover, Koch, Hansen), lunar flyby 6 Apr – a new record
distance from Earth (252,756 miles), the first humans near the Moon since Apollo 17 (Dec 1972); splashdown 10 Apr 2026."""
import sys, math
from PIL import Image
import hist_engine3 as E
from hist_engine3 import put, pr, eback, lerp, glow_text, GOLD, WHITE
import fx as FX
FX.set_year(2010)
import world_data_1991 as A_, world_data_1993eu as U_, world_data_1997eu as F_, world_data_2004eu as G_, world_data_2010 as W_, world_data_2026 as B_
import world_peoples as WP

S = eval(open("/home/claude/shortgen/vo_ep35/spans.txt").read())
s = [a for a, b in S]; en = [b for a, b in S]
DUR = round(en[-1] + 1.1, 2)
BRUSSELS = (4.35, 50.85); OSLO = (10.75, 59.91); FRANKFURT = (8.68, 50.11); PRETORIA = (28.19, -25.75); CAPETOWN = (18.42, -33.92)
ROBBEN = (18.37, -33.80); HK = (114.17, 22.30); BAIK = (63.34, 45.92); SHANGHAI = (121.5, 31.2); TOKYO = (139.7, 35.7)
JUBA = (31.58, 4.85); KHARTOUM = (32.53, 15.5); WUHAN = (114.3, 30.6); KSC = (-80.60, 28.61); DELHI = (77.2, 28.6); BEIJING = (116.4, 39.9)
shots = [(20.0, 32.0, 2950), (20.0, 40.0, 2950), (12.0, 54.0, 950), (24.5, -29.0, 620), (114.1, 22.45, 230), (63.4, 47.0, 1000),
         (15.0, 50.5, 980), (118.0, 29.0, 1300), (31.0, 9.0, 760), (100.0, 30.0, 2950), (97.0, 27.0, 1500), (-80.0, 30.5, 760),
         (20.0, 30.0, 2950)]
ZOOM = {7: (s[7] + 3.4, (72.0, 18.0, 2950)), 9: (s[9] + 3.2, (5.0, 30.0, 2950))}
endshot = list(shots)
for i, (t, sh) in ZOOM.items(): endshot[i] = sh
keys = [(0.0, *shots[0]), (s[0] + 5.0, 26.0, 34.0, 2900)]
for i in range(1, len(shots)):
    a, b = endshot[i - 1], shots[i]
    if i >= 2 and (abs(a[0] - b[0]) > 25 or abs(a[1] - b[1]) > 20):     # long jumps: pull out, then drop in
        keys += [(s[i] - 0.85, *a), (s[i] - 0.2, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 2000), (s[i] + 0.6, *b)]
        continue
    keys.append((s[i] - 0.85, *a))
    keys.append((s[i] + 0.35, *b))
keys.append((DUR, *shots[-1]))
for i, (t, sh) in ZOOM.items():       # mid-line moves
    a = shots[i]
    keys += [(t - 0.6, *a), (t + 1.6, *sh)]
keys = sorted(keys, key=lambda k: k[0])

SW_AU = (s[3] - 0.7, s[3] - 0.3)          # 1991 -> 1993 (EU-12) map while flying from Europe to South Africa
SW_UF = (s[5] - 0.7, s[5] - 0.3)          # 1993 -> 1997 (EU-15, Hong Kong Chinese) while flying from Hong Kong to Baikonur
SW_FG = (s[6] + 6.3, s[6] + 6.7)          # EU-15 -> EU-25 map after the 2004 enlargement has spread
SW_GW = (s[7] - 0.7, s[7] - 0.3)          # 2004 (EU blue) -> 2010 countries while flying to China
SW_WB = (s[8] + 3.4, s[8] + 3.8)          # 2010 -> 2026 map after South Sudan appears
reveals = [dict(key="eu12_gain", t0=s[2] + 0.5, t1=s[2] + 3.0, until=SW_AU[1] + 0.1),
           dict(key="hk_gain", t0=s[4] + 3.6, t1=s[4] + 5.4, until=SW_UF[1] + 0.1),
           dict(key="eu04_gain", t0=s[6] + 3.7, t1=s[6] + 6.0, until=SW_FG[1] + 0.1),
           dict(key="ss_gain", t0=s[8] + 0.6, t1=s[8] + 2.8, until=SW_WB[1] + 0.1)]

ev = lambda txt, pos, a, b, col=GOLD: dict(text=txt, pos=pos, kind="event", t_in=a, t_out=b, color=col)
lb = lambda txt, pos, a, b, col, kind="mid": dict(text=txt, pos=pos, kind=kind, t_in=a, t_out=b, color=col)
CYN = (110, 200, 230); WT = (240, 230, 200); RRED = (232, 64, 72); EUL = (120, 160, 245); CHN = (240, 120, 110)
labels = [
    # hook: the world today
    lb("AFRICA", (20.0, 8.0), 0.6, en[0] + 0.2, WT, kind="emp"), lb("EUROPE", (15.0, 52.0), 0.9, en[0] + 0.2, WT, kind="emp"),
    # 1993 the EU; 1994 Norway says No
    lb("EUROPEAN UNION", (5.0, 47.0), s[2] + 1.2, en[2] + 0.2, EUL, kind="emp"), ev("BRUSSELS", (BRUSSELS[0] - 1.8, BRUSSELS[1] + 0.9), s[2] + 0.6, s[2] + 3.6),
    lb("NORWAY", (8.3, 60.6), s[2] + 3.6, en[2] + 0.2, WT), ev("OSLO", (OSLO[0] + 2.4, OSLO[1] - 1.2), s[2] + 3.8, en[2] + 0.2),
    # 1994 South Africa
    lb("SOUTH AFRICA", (24.0, -30.5), s[3] + 0.4, en[3] + 0.2, WT, kind="emp"), ev("PRETORIA", (PRETORIA[0] + 1.5, PRETORIA[1] + 0.9), s[3] + 3.2, en[3] + 0.2),
    ev("ROBBEN ISLAND", (ROBBEN[0] + 4.6, ROBBEN[1] - 0.3), s[3] + 1.4, en[3] + 0.2, RRED),
    # 1997 Hong Kong
    ev("HONG KONG", (HK[0] + 0.35, HK[1] - 0.6), s[4] + 0.6, en[4] + 0.2), lb("CHINA", (113.4, 23.6), s[4] + 0.5, en[4] + 0.2, CHN, kind="emp"),
    # 1998 the ISS
    ev("BAIKONUR", (BAIK[0], BAIK[1] - 1.3), s[5] + 0.4, en[5] + 0.2), lb("KAZAKHSTAN", (68.5, 49.0), s[5] + 0.4, en[5] + 0.2, CYN),
    # 2002 euro; 2004 enlargement
    lb("EUROPEAN UNION", (11.0, 44.0), s[6] + 0.4, en[6] + 0.2, EUL, kind="emp"), ev("FRANKFURT", (FRANKFURT[0] + 0.3, FRANKFURT[1] - 0.8), s[6] + 0.6, s[6] + 3.6),
    lb("POLAND", (19.5, 52.2), s[6] + 4.6, en[6] + 0.2, WT, kind="small"), lb("HUNGARY", (19.3, 47.1), s[6] + 4.9, en[6] + 0.2, WT, kind="small"),
    lb("BALTIC STATES", (24.5, 57.3), s[6] + 5.1, en[6] + 0.2, WT, kind="small"),
    # 2010 China rises
    lb("CHINA", (104.0, 34.0), s[7] + 0.4, en[7] + 0.2, CHN, kind="emp"), lb("JAPAN", (133.6, 35.2), s[7] + 0.6, s[7] + 3.4, WT),
    ev("SHANGHAI", (SHANGHAI[0] + 2.6, SHANGHAI[1] - 0.6), s[7] + 0.6, s[7] + 3.4),
    # 2011 South Sudan
    lb("SOUTH SUDAN", (30.0, 7.3), s[8] + 2.0, en[8] + 0.2, (150, 230, 170), kind="emp"), lb("SUDAN", (30.0, 15.5), s[8] + 0.4, en[8] + 0.2, WT),
    ev("JUBA", (JUBA[0] + 1.3, JUBA[1] - 0.6), s[8] + 0.6, en[8] + 0.2),
    # 2022-23 eight billion; India and China
    lb("INDIA", (78.5, 22.0), s[10] + 0.4, en[10] + 0.2, (245, 175, 90), kind="emp"), lb("CHINA", (104.0, 34.5), s[10] + 0.4, en[10] + 0.2, CHN, kind="emp"),
    # 2026 Artemis II
    ev("KENNEDY SPACE CENTER", (KSC[0] + 0.2, KSC[1] - 1.4), s[11] + 0.4, en[11] + 0.2), lb("UNITED STATES", (-86.8, 33.2), s[11] + 0.4, en[11] + 0.2, WT),
]
labels += WP.labels(B_, 2026, 0.6, s[1])
labels += WP.labels(A_, 1991, s[1] + 0.8, SW_AU[0])
labels += WP.labels(U_, 1994, SW_AU[1], SW_UF[0])
labels += WP.labels(F_, 2000, SW_UF[1], SW_GW[0])
labels += WP.labels(W_, 2010, SW_GW[1], SW_WB[0])
labels += WP.labels(B_, 2026, SW_WB[1], s[12])

ticker = [(0, 2026), (s[1], 2026), (s[1] + 1.3, 1991)]
for t, y in ((s[2], 1993), (s[2] + 3.6, 1994), (s[4], 1997), (s[5], 1998), (s[6], 2002), (s[6] + 3.6, 2004), (s[7], 2010),
             (s[8], 2011), (s[9], 2020), (s[10], 2022), (s[10] + 2.6, 2023), (s[11], 2026)):
    ticker += [(t, ticker[-1][1]), (t + 0.5, y)]
ticker.append((DUR, 2026))
hd = lambda i, l1, l2, c2=GOLD, **kw: dict(dict(t0=s[i] + 0.1, t1=en[i] + 0.2, l1=l1, l2=l2, c2=c2), **kw)
headings = [dict(t0=0.15, t1=en[0], l1="YEAR 2026", l2="THE WORLD TODAY", c2=GOLD),
            hd(1, "LET'S GO BACK TO", "YEAR 1991"), hd(2, "1 NOVEMBER 1993", "THE EUROPEAN UNION", CYN, t1=s[2] + 3.5),
            dict(t0=s[2] + 3.7, t1=en[2] + 0.2, l1="NOVEMBER 1994", l2="NORWAY SAYS NO", c2=RRED),
            hd(3, "MAY 1994", "PRESIDENT MANDELA"), hd(4, "1 JULY 1997", "HONG KONG RETURNS", RRED),
            hd(5, "20 NOVEMBER 1998", "THE SPACE STATION", CYN), hd(6, "1 JANUARY 2002", "EURO CASH", t1=s[6] + 3.5),
            dict(t0=s[6] + 3.7, t1=en[6] + 0.2, l1="1 MAY 2004", l2="TEN NEW MEMBERS", c2=CYN),
            hd(7, "2010", "CHINA RISES", RRED), hd(8, "9 JULY 2011", "SOUTH SUDAN", CYN),
            hd(9, "MARCH 2020", "A PANDEMIC", RRED), hd(10, "15 NOVEMBER 2022", "8 BILLION PEOPLE", t1=s[10] + 2.5),
            dict(t0=s[10] + 2.7, t1=en[10] + 0.2, l1="APRIL 2023", l2="INDIA OVERTAKES CHINA", c2=GOLD),
            hd(11, "APRIL 2026", "BACK TO THE MOON", CYN)]

PP = lambda who, name, sub, a, b, x=780, y=1180: dict(type="person", who=who, name=name, sub=sub, t0=a, t1=b, screen=(x, y))
VH = lambda kind, path, a, b, **kw: dict(type="vehicle", kind=kind, path=path, t0=a, t1=b, **kw)
GL = lambda pos, a, b, r=200, a0=40, a1=110: dict(type="glow", pos=pos, t0=a, t1=b, radius=r, a0=a0, a1=a1)
IC = lambda icon, pos, a, b, sc=0.5: dict(type="icon", icon=icon, pos=pos, t0=a, t1=b, scale=sc)
CITIES = [(139.7, 35.7, 1.5), (77.2, 28.6, 1.4), (121.5, 31.2, 1.4), (-46.6, -23.5, 1.2), (-99.1, 19.4, 1.2), (31.2, 30.0, 1.1),
          (72.9, 19.1, 1.2), (116.4, 39.9, 1.2), (90.4, 23.8, 1.1), (-74.0, 40.7, 1.2), (3.4, 6.5, 1.1), (67.0, 24.9, 1.0),
          (29.0, 41.0, 1.0), (-0.1, 51.5, 1.0), (2.35, 48.86, 0.9), (37.6, 55.75, 1.0), (106.8, -6.2, 1.2), (121.0, 14.6, 1.0),
          (15.3, -4.3, 1.0), (-77.0, -12.0, 0.9), (100.5, 13.75, 0.9), (51.4, 35.7, 0.9), (-118.2, 34.0, 1.0), (-58.4, -34.6, 1.0),
          (28.0, -26.2, 0.8), (127.0, 37.55, 1.0), (88.4, 22.6, 1.0), (113.3, 23.1, 1.2), (106.5, 29.5, 0.9), (46.7, 24.7, 0.8),
          (39.3, -6.8, 0.8), (36.8, -1.3, 0.8), (38.7, 9.0, 0.8), (-3.7, 40.4, 0.8), (13.4, 52.5, 0.8), (12.5, 41.9, 0.8),
          (-87.6, 41.9, 0.9), (-79.4, 43.7, 0.8), (151.2, -33.9, 0.8), (-43.2, -22.9, 1.0), (-74.1, 4.7, 0.9), (44.4, 33.3, 0.8)]
DENSE = [(77.6, 12.97, 1.0), (80.3, 13.1, 0.9), (78.5, 17.4, 0.9), (72.6, 23.0, 0.9), (81.0, 26.8, 0.8), (85.1, 25.6, 0.8),
         (73.8, 18.5, 0.8), (75.8, 26.9, 0.7), (104.1, 30.7, 1.0), (114.3, 30.6, 1.0), (108.9, 34.3, 0.9), (114.1, 22.5, 1.1),
         (117.2, 39.1, 1.0), (126.6, 45.8, 0.8), (123.4, 41.8, 0.8), (118.8, 32.1, 0.9), (113.6, 34.75, 0.9), (120.2, 30.3, 0.9),
         (85.8, 20.3, 0.7), (76.9, 8.5, 0.7), (91.8, 26.1, 0.6), (102.7, 25.0, 0.7), (112.9, 28.2, 0.8), (119.3, 26.1, 0.8)]
TO_EUROPE = [SHANGHAI, (122.6, 28.0), (119.0, 21.5), (111.0, 12.0), (104.6, 1.6), (98.5, 5.0), (92.0, 6.0), (80.5, 5.6), (66.0, 11.0),
             (52.0, 12.6), (43.4, 12.6), (38.5, 19.5), (34.0, 27.0), (32.6, 29.9)]
TO_AFRICA = [(114.0, 21.8), (110.5, 12.0), (104.8, 1.2), (96.0, -2.0), (80.0, -10.0), (60.0, -22.0), (40.0, -30.0), (31.5, -30.4)]
TO_AUS = [(122.4, 30.0), (126.5, 22.0), (127.0, 10.0), (130.0, 0.0), (135.0, -8.0), (142.5, -10.0), (150.0, -20.0), (153.5, -27.0)]
JETS = [[(-73.8, 40.6), (-50.0, 49.0), (-25.0, 53.0), (-0.45, 51.47)], [(2.55, 49.0), (20.0, 41.0), (40.0, 32.0), (55.36, 25.25)],
        [(55.36, 25.25), (65.0, 22.0), (73.0, 20.0), (77.1, 28.56)], [(28.2, -26.1), (30.0, -5.0), (31.4, 15.0), (31.4, 30.1)],
        [(-0.45, 51.47), (-20.0, 30.0), (-35.0, 5.0), (-46.5, -23.4)]]
WAVE = [(WUHAN, 0.0), ((9.19, 45.46), 1.0), ((51.4, 35.7), 1.3), ((-3.7, 40.4), 1.7), ((-74.0, 40.7), 2.6), ((-46.6, -23.5), 3.0),
        ((77.2, 28.6), 3.4), ((28.0, -26.2), 3.8)]
fx = [
    # hook: the world today - city lights everywhere, jets criss-crossing the planet
    dict(type="cities", cities=CITIES, t0=0.3, t1=3.5, until=en[0] + 0.25),
    *[VH("jet", p, 0.4 + 0.5 * k, 4.2 + 0.3 * k, until=en[0] + 0.25) for k, p in enumerate(JETS)],
    # 1993: the EU is born in Brussels and Maastricht; 1994: Norway votes No
    GL(BRUSSELS, s[2] + 0.5, s[2] + 3.4, 90, 60, 190), GL(OSLO, s[2] + 3.8, en[2] + 0.2, 70, 60, 190),
    # 1994: Mandela - from Robben Island to the Union Buildings in Pretoria
    GL(ROBBEN, s[3] + 1.4, s[3] + 4.0, 45, 60, 180), GL(PRETORIA, s[3] + 3.4, en[3] + 0.2, 70, 60, 190),
    dict(type="cities", cities=[(28.19, -25.75, 1.0), (28.0, -26.2, 1.2), (18.42, -33.92, 1.0), (31.0, -29.86, 1.0), (25.6, -33.96, 0.7),
                                (26.2, -29.1, 0.6)], t0=s[3] + 0.5, t1=s[3] + 2.5, until=en[3] + 0.2),
    PP("mandela", "NELSON MANDELA", "PRESIDENT OF SOUTH AFRICA", s[3] + 0.4, en[3] + 0.2, x=780),
    # 1997: Hong Kong - the British royal yacht sails away; China's colour takes the city
    VH("warship", [(114.17, 22.27), (114.3, 22.0), (114.6, 21.6)], s[4] + 4.4, en[4] - 0.2, until=en[4] + 0.2, scale=0.7),
    GL(HK, s[4] + 3.6, en[4] + 0.2, 60, 60, 190),
    # 1998: a Proton rocket lifts Zarya from Baikonur
    VH("rocket", [BAIK], s[5] + 0.5, s[5] + 3.8, until=en[5] + 0.2, height=760),
    # 2002: euro cash (Frankfurt: European Central Bank); 2004: ten new members
    IC("gold", (FRANKFURT[0], FRANKFURT[1] + 1.3), s[6] + 0.6, s[6] + 3.5, 0.5),
    GL((19.0, 51.5), s[6] + 3.8, en[6] + 0.2, 160, 60, 200),
    # 2010: China's container ships sail to Europe, Africa and Australia
    dict(type="cities", cities=[c for c in CITIES + DENSE if 100 < c[0] < 125 and 20 < c[1] < 42], t0=s[7] + 0.3, t1=s[7] + 2.0, until=en[7] + 0.2),
    VH("container", TO_EUROPE, s[7] + 0.6, en[7] - 0.2, until=en[7] + 0.2, scale=0.9),
    VH("container", TO_AFRICA, s[7] + 1.2, en[7] - 0.1, until=en[7] + 0.2, scale=0.9),
    VH("container", TO_AUS, s[7] + 1.0, en[7] - 0.3, until=en[7] + 0.2, scale=0.9),
    # 2011: South Sudan
    GL(JUBA, s[8] + 0.6, s[8] + 3.4, 80, 60, 190),
    dict(type="cities", cities=CITIES + DENSE, t0=s[8] + 4.2, t1=s[8] + 5.8, until=en[8] + 0.2),
    # 2020: the virus spreads around the world; lockdowns put out the city lights; vaccines
    *[IC("virus", p, s[9] + 0.5 + dt, en[9] + 0.1, 0.42) for p, dt in WAVE],
    dict(type="cities", cities=CITIES, t0=s[9] + 0.2, t1=s[9] + 0.8, until=s[9] + 3.6),
    # 2022-23: eight billion; India passes China
    dict(type="cities", cities=CITIES + DENSE, t0=s[10] + 0.3, t1=s[10] + 2.2, until=en[10] + 0.2),
    IC("people", (88.0, 29.5), s[10] + 0.6, s[10] + 2.6, 0.55),
    GL(DELHI, s[10] + 2.8, en[10] + 0.2, 140, 60, 200),
    # 2026: Artemis II lifts off from Kennedy Space Center
    VH("rocket", [KSC], s[11] + 0.4, s[11] + 4.0, until=en[11] + 0.2, height=860),
    GL(KSC, s[11] + 0.4, en[11] + 0.2, 70, 60, 190),
    # outro: the whole lit-up world
    dict(type="cities", cities=CITIES + DENSE, t0=s[12] - 0.3, t1=s[12] + 1.0, until=DUR),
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
    dim = Image.new("RGBA", (E.W, E.H), (2, 6, 14, int(195 * pr(lt, 0, 0.5)))); fr.paste(dim, (0, 0), dim)
    k = eback(pr(lt, 0, 0.35), 2.2)
    put(fr, glow_text("FROM YEAR 1", 60, WHITE), 540, 640, scale=min(k, 1.1), alpha=min(1, k * 2))
    k2 = eback(pr(lt, 0.3, 0.65), 2.4)
    put(fr, glow_text("TO 2026", 130, GOLD), 540, 790, scale=lerp(1.5, 1, k2) if k2 < 1 else k2, alpha=min(1, k2 * 2))
    put(fr, glow_text("THE STORY SO FAR", 44, WHITE), 540, 930, alpha=pr(lt, 0.8, 1.1))
    put(fr, glow_text("FOLLOW THE SERIES", 44, GOLD), 540, 1260, alpha=pr(lt, 1.3, 1.6))

CFG = dict(episode=35, dur=DUR, base_a="/home/claude/shortgen/hd_1991.png", base_b="/home/claude/shortgen/hd_2026.png",
           extra_bases=dict(U="/home/claude/shortgen/hd_1993eu.png", F="/home/claude/shortgen/hd_1997eu.png",
                            G="/home/claude/shortgen/hd_2004eu.png", W="/home/claude/shortgen/hd_2010.png"),
           regions="/home/claude/shortgen/regions_ep35_hd.pkl", keys=keys, routes=routes,
           base_switches=[(s[1], s[1] + 1.0, "B", "A"), (SW_AU[0], SW_AU[1], "A", "U"), (SW_UF[0], SW_UF[1], "U", "F"),
                          (SW_FG[0], SW_FG[1], "F", "G"), (SW_GW[0], SW_GW[1], "G", "W"), (SW_WB[0], SW_WB[1], "W", "B")],
           reveals=reveals, labels=labels, pins=[], cards=[], ticker=ticker, header_in=s[1], header_out=s[12] + 0.2,
           rewind=[(s[1], s[1] + 1.4)], hook=hook, outro=outro, headings=headings, emblems=[],
           vig_strength=vig, fx=fx, flashes=[(0.15, 0.35), (s[2] + 0.6, 0.2), (s[3] + 0.5, 0.2), (s[4] + 3.6, 0.2), (s[5] + 0.6, 0.25),
                                              (s[6] + 0.6, 0.2), (s[7] + 0.5, 0.2), (s[8] + 0.6, 0.2), (s[9] + 0.5, 0.2), (s[10] + 0.4, 0.2),
                                              (s[11] + 0.5, 0.3), (s[12] + 0.6, 0.25)])
E.setup(CFG)

if __name__ == "__main__":
    E.main(sys.argv)

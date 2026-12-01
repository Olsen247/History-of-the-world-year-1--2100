"""Builds the worlds for Episode 35 (Year 2026: the world today) from the end-1991 world (ep34_world, stage 3).
Changes 1991-2026 (all snapped to the historical-basemaps dataset world_2010, A. Ourednik, GPL-3.0):
- 1 Jan 1993 Czech Republic + Slovakia; 1992 Slovenia, Croatia, Bosnia and Herzegovina, FR Yugoslavia (Serbia and
  Montenegro), Macedonia (UN member 1993); 24 May 1993 Eritrea leaves Ethiopia.
- 1 Nov 1993 the European Union (EU-12): Belgium, Denmark, France, Germany, Greece, Ireland, Italy, Luxembourg, Netherlands,
  Portugal, Spain, United Kingdom.  1 Jan 1995 + Austria, Finland, Sweden (EU-15).  1 May 2004 + Cyprus, Czech Republic,
  Estonia, Hungary, Latvia, Lithuania, Malta, Poland, Slovakia, Slovenia (EU-25).  (Greenland left the EEC in 1985.)
- 1 Jul 1997 Hong Kong returns to China.  20 May 2002 East Timor (Timor-Leste).  3 Jun 2006 Montenegro.
- 9 Jul 2011 South Sudan.  East Timor and South Sudan use Natural Earth shapes (world-atlas countries-50m) as OVERLAYs.
Stages: "u" = late 1993 with EU-12 drawn as one blue union; "f" = 1995-2003 with EU-15 (Hong Kong Chinese);
        "g" = May 2004 with EU-25; "w" = 2010 countries; "z" = 2026 countries (with South Sudan)."""
import json
import ep34_world as _W34
import ep26_world as _W26

def D10(nm):
    """All features of a country in the 2010 dataset (Italy, for example, is split into three)."""
    out = []
    for ft in json.load(open(_W26.HB % 2010))["features"]:
        if (ft.get("properties") or {}).get("NAME") == nm and ft.get("geometry"):
            out += _W26._W25._rings(ft["geometry"])
    return out
# small islands missing from the dataset's country shapes (Danish islands, West Frisian islands)
EU_EXTRA = [[(10.0, 54.55), (12.72, 54.55), (12.72, 56.15), (10.0, 56.15)], [(4.7, 52.95), (6.95, 52.95), (6.95, 53.55), (4.7, 53.55)]]
EU_COL = (80, 140, 240)
EU12 = ["Belgium", "Denmark", "France", "Germany", "Greece", "Ireland", "Italy", "Luxembourg", "Netherlands", "Portugal", "Spain",
        "United Kingdom"]
EU95 = ["Austria", "Finland", "Sweden"]
EU04 = ["Cyprus", "Czech Republic", "Estonia", "Hungary", "Latvia", "Lithuania", "Malta", "Poland", "Slovakia", "Slovenia"]
CHINA = "PEOPLE'S REPUBLIC OF CHINA"


def ne(name):
    """Outer rings of a Natural Earth 1:50m country (world-atlas countries-50m.json)."""
    t = json.load(open("/home/claude/geo/node_modules/world-atlas/countries-50m.json"))
    sx, sy = t["transform"]["scale"]; tx, ty = t["transform"]["translate"]
    arcs = []
    for a in t["arcs"]:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)
    def ring(idx):
        out = []
        for i in idx:
            pts = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(pts if not out else pts[1:])
        return out
    for g in t["objects"]["countries"]["geometries"]:
        if g["properties"]["name"] == name:
            polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
            return [ring(p[0]) for p in polys]
    raise KeyError(name)


def build(stage="z"):
    out, ov = _W34.build(1991, 3)
    col = {e[0]: e[1] for e in out}
    # 1992-93: Czechoslovakia and Yugoslavia split, Eritrea independent
    out = [e for e in out if e[0] not in ("CZECHOSLOVAKIA", "YUGOSLAVIA", "ERITREA")]
    out += [("CZECH REPUBLIC", (120, 150, 215), D10("Czech Republic"), (0, 0)), ("SLOVAKIA", (215, 120, 120), D10("Slovakia"), (0, 0)),
            ("SLOVENIA", (130, 195, 140), D10("Slovenia"), (0, 0)), ("CROATIA", (225, 110, 95), D10("Croatia"), (0, 0)),
            ("BOSNIA AND HERZEGOVINA", (235, 200, 90), D10("Bosnia and Herzegovina"), (0, 0)),
            ("MACEDONIA", (230, 160, 70), D10("Macedonia"), (0, 0)), ("ERITREA", (95, 160, 200), D10("Eritrea"), (0, 0))]
    if stage in ("u", "f", "g"):
        out.append(("SERBIA AND MONTENEGRO", (165, 120, 175), D10("Serbia") + D10("Montenegro"), (0, 0)))
    else:
        out += [("SERBIA", (165, 120, 175), D10("Serbia"), (0, 0)), ("MONTENEGRO", (110, 175, 190), D10("Montenegro"), (0, 0))]
    # the Pearl River delta coast (Shenzhen/Dongguan) is blank in the dataset: give it to China (Hong Kong, drawn later, wins)
    out = [(n, c, (list(p) + [[(112.8, 21.7), (114.62, 21.7), (114.62, 23.2), (112.8, 23.2)]]) if n == CHINA else p, q) for n, c, p, q in out]
    # Hong Kong: British until 1 July 1997
    out.append(("HONG KONG", col["BRITAIN"] if stage == "u" else col[CHINA], D10("Hong Kong"), (0, 0)))
    # East Timor (2002) and South Sudan (2011) - not in the dataset, so drawn as overlays on their old owners
    if stage in ("w", "z"):
        out.append(("EAST TIMOR", (230, 170, 80), ne("Timor-Leste"), (0, 0))); ov["EAST TIMOR"] = ["INDONESIA"]
    if stage == "z":
        out.append(("SOUTH SUDAN", (95, 170, 120), ne("S. Sudan"), (30.5, 7.5))); ov["SOUTH SUDAN"] = ["SUDAN"]
    # the European Union as one blue area (drawn last, so it wins over its members' own colours)
    eu = {"u": EU12, "f": EU12 + EU95, "g": EU12 + EU95 + EU04}.get(stage)
    if eu:
        out.append(("EUROPEAN UNION", EU_COL, [r for nm in eu for r in D10(nm)] + EU_EXTRA, (8.0, 48.5)))
    return out, ov

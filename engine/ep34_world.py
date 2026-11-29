"""Builds the worlds for Episode 34 (Year 1991: the Soviet Union falls; the Gulf War) from the 1975 world (ep33_world, stage 1).
1989 (stage 0) = the 1975 world plus the new states of 1975-84: Mozambique (25 Jun 1975), Papua New Guinea (16 Sep 1975),
       Angola (11 Nov 1975), Suriname (25 Nov 1975), Djibouti (27 Jun 1977), Zimbabwe (18 Apr 1980), Belize (21 Sep 1981),
       Brunei (1 Jan 1984). Spain leaves Western Sahara (Feb 1976) - the territory is disputed, so it gets a neutral colour.
       Germany is still split, the USSR is whole.
1990k (stage 1) = after 3 Oct 1990: Namibia (21 Mar 1990), Yemen unified (22 May 1990), Germany reunified (3 Oct 1990),
       Kuwait occupied by Iraq (2 Aug 1990 - 26/28 Feb 1991, shown in Iraq's colour).
1991a (stage 2) = spring-autumn 1991: Kuwait freed, the USSR still whole.
1991 (stage 3) = after 25/26 Dec 1991: the 15 former Soviet republics (Baltic states recognised in Sept 1991).
       Yugoslavia keeps one colour (Slovenia and Croatia were only recognised internationally in Jan 1992).
Stages 0-2 snap to the historical-basemaps dataset world_1960, stage 3 to world_1994 (A. Ourednik, GPL-3.0)."""
import ep33_world as _W33
import ep26_world as _W26

D = _W33.D
D94 = lambda nm: _W26._ds(1994, nm)
NEW_1989 = [("MOZAMBIQUE", "Mozambique", (230, 170, 70)), ("PAPUA NEW GUINEA", "Papua New Guinea", (200, 80, 80)),
            ("ANGOLA", "Angola", (200, 70, 80)), ("SURINAME", "Suriname", (90, 170, 110)), ("DJIBOUTI", "Djibouti", (120, 190, 220)),
            ("ZIMBABWE", "Zimbabwe", (110, 175, 90)), ("BELIZE", "Belize", (90, 140, 210)), ("BRUNEI", "Brunei", (230, 200, 80)),
            ("WESTERN SAHARA", "Western Sahara", (196, 186, 160))]
GERMANY_COL = (225, 205, 110)
IRAQ_COL = (160, 140, 90)
SOV_REPS = [("RUSSIA", "Russia", (110, 165, 140), (90.0, 62.0)), ("UKRAINE", "Ukraine", (235, 125, 60), (31.5, 49.0)),
            ("BELARUS", "Byelarus", (150, 120, 190), (28.0, 53.5)), ("ESTONIA", "Estonia", (100, 150, 215), (0, 0)),
            ("LATVIA", "Latvia", (190, 90, 120), (0, 0)), ("LITHUANIA", "Lithuania", (150, 190, 90), (0, 0)),
            ("MOLDOVA", "Moldova", (170, 130, 200), (0, 0)), ("GEORGIA", "Georgia", (220, 120, 100), (0, 0)),
            ("ARMENIA", "Armenia", (230, 160, 70), (0, 0)), ("AZERBAIJAN", "Azerbaijan", (100, 170, 200), (0, 0)),
            ("KAZAKHSTAN", "Kazakhstan", (120, 190, 220), (67.0, 48.0)), ("UZBEKISTAN", "Uzbekistan", (200, 170, 90), (0, 0)),
            ("TURKMENISTAN", "Turkmenistan", (150, 200, 140), (0, 0)), ("KYRGYZSTAN", "Kyrgyzstan", (220, 110, 140), (0, 0)),
            ("TAJIKISTAN", "Tajikistan", (160, 150, 220), (0, 0))]


def build(year=1991, stage=3):
    out, ov = _W33.build(1975, 1)
    for nm, dsn, col in NEW_1989:
        out = [e for e in out if e[0] != nm]
        out.append((nm, col, D(dsn), (0, 0)))
    if stage >= 1:
        out.append(("NAMIBIA", (120, 170, 220), D("Namibia"), (0, 0)))
        out.append(("YEMEN", (200, 120, 90), D("Yemen"), (0, 0)))
        out = [e for e in out if e[0] not in ("EAST GERMANY", "WEST GERMANY")]
        out.append(("GERMANY", GERMANY_COL, D("West Germany") + D("East Germany"), (10.4, 51.0)))
    if stage == 1:
        out = [e for e in out if e[0] != "KUWAIT"]
        iq = [e for e in out if e[0] == "IRAQ"][0]
        out = [e for e in out if e[0] != "IRAQ"] + [("IRAQ", iq[1], iq[2] + D("Kuwait"), iq[3])]
    if stage >= 3:
        out = [e for e in out if e[0] != "SOVIET UNION"]
        for nm, dsn, col, pos in SOV_REPS:
            out.append((nm, col, D94(dsn), pos))
    return out, ov

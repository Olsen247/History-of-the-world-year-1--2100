import sys
SEG = [
 (0.30, 6.69, 'In|y 1991,|r the_biggest|y country|y on_Earth|g broke|r into_fifteen|c pieces.|r How?|y'),
 (7.19, 8.39, ''),
 (8.64, 15.09, 'December|y 1979:|r Soviet|r tanks|y roll_into|y Afghanistan|c – a_war|y of_nearly|y ten_years|r begins.|y'),
 (15.49, 21.73, '1980:|y Saddam|r Hussein|r invades|y Iran|c – eight_years|y of_trenches|y and_poison|g gas.|r'),
 (22.13, 29.98, '1985:|y Gorbachev|r takes_power.|y Soon_come|y glasnost|g and|y perestroika|g – openness|c and_reform.|c'),
 (30.38, 37.25, 'April|y 1986:|r reactor|y four|y explodes|r at|y Chernobyl.|g Radioactive|r fallout|y reaches|y Norway.|c'),
 (37.65, 44.78, "1989:|y Soviet|r troops|y leave|g Afghanistan,|c and_Poland's|y Solidarity|g wins|y partly_free|c elections.|y"),
 (45.18, 52.03, '9_November|y 1989:|r the_Berlin|y Wall|g falls.|r Communist|r rule|y crumbles|y across|y Eastern_Europe.|c'),
 (52.43, 59.02, 'August|y 1990:|r Iraq|r seizes|y Kuwait.|c Two_months|y later,|y Germany|g is_one|y country|y again.|g'),
 (59.42, 67.28, '1991:|y Desert|g Storm.|g Five_weeks|y of_stealth|c jets|y and_smart|y bombs|r – then_tanks|y free|g Kuwait|c in_100|r hours.|y'),
 (67.68, 76.12, 'August|y 1991:|r hardliners|r seize_power.|y Yeltsin|c climbs_onto|y a_tank|y – and_the|y coup|r collapses|g in_three|y days.|y'),
 (76.52, 83.09, "Christmas_Day|y 1991:|r the_red|r flag|y comes_down.|y Fifteen|g countries|y take_the|y Soviet_Union's|c place.|y"),
 (83.49, 88.23, 'Next time:|y 2026|r – the_world|c today.|y Follow the series!|y'),
]
out = []
for a, b, txt in SEG:
    words = txt.split(); groups = []; cur = []
    for w in words:
        cur.append(w)
        plain = w.split("|")[0]
        if len(cur) >= 3 or plain.endswith((".", ",", "!", ":", "?")) or sum(len(x.split("|")[0]) for x in cur) >= 17:
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    lens = [sum(len(x.split("|")[0]) + 2 for x in g) for g in groups]; tot = sum(lens); t = a
    for g, L in zip(groups, lens):
        d = (b - a) * L / tot
        out.append(f"{t:.2f} {t + d - 0.03:.2f} " + " ".join(g)); t += d
open(sys.argv[1], "w").write("\n".join(out) + "\n")
narr = ["NARRATION SCRIPT – History of the World, Episode 34: Year 1991", "(read along with the on-screen captions; times in seconds)", ""]
for a, b, txt in SEG:
    narr.append(f"[{a:05.1f}–{b:04.1f}]  " + " ".join(w.split("|")[0] for w in txt.split()).replace("_", " "))
open(sys.argv[2], "w").write("\n".join(narr) + "\n")

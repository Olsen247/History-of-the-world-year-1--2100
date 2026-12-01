import sys
SEG = [
 (0.30, 5.64, 'Almost|y three_billion|g more|y people,|y a_planet|c online|c – and_humans|y back|y around_the|y Moon.|g'),
 (6.14, 7.34, ''),
 (7.59, 15.69, '1993:|y the_European|c Union|c is_born.|g A_year|y later,|y Norway|r votes|y No|r – for_the|y second|y time.|y'),
 (16.09, 24.05, "1994:|y South_Africa's|c first|y all-race|g election|y makes|y Nelson|g Mandela|g – 27_years|r a_prisoner|y – president.|g"),
 (24.45, 31.51, '1997:|y after_more|y than_150|r years|y as_a|y British|r colony,|y Hong_Kong|c is_handed|y back_to|y China.|r'),
 (31.91, 39.29, '1998:|y the_first|y piece_of|y the_International|c Space|c Station|c is_launched.|g Since_2000,|y it_has|y never|r been_empty.|y'),
 (39.69, 47.11, '2002:|y euro|g cash|g arrives_in|y twelve|c countries.|y In_2004,|y ten_more|g nations|y join_the|y EU|c at_once.|y'),
 (47.51, 53.98, "2010:|y China|r passes|y Japan|c as_the|y world's|y second-biggest|g economy,|y shipping|y goods|y across|y every|c ocean.|c"),
 (54.38, 62.15, "2011:|y South_Sudan|g becomes_the|y world's|y newest|c country.|y That_same|y year,|y humanity|y passes|y seven|r billion|r people.|y"),
 (62.55, 70.10, '2020:|y a_new|y coronavirus|r spreads|y worldwide.|r Lockdowns|y shut|r whole|y countries|y – and|y vaccines|g arrive|y within_a|y year.|g'),
 (70.50, 77.72, 'November|y 2022:|r we_pass|y eight|g billion.|g A_few|y months_later,|y India|c overtakes|y China|r as_the|y most|y populous|g country.|y'),
 (78.12, 82.93, 'April|y 2026:|r Artemis_II|c carries|y four|g astronauts|y around_the|y Moon|g – farther|y from_Earth|c than_any|y humans|y before.|r'),
 (83.33, 87.56, "From_Year_1|y to_today|g – that's|y our_story|c so_far.|y Follow the series!|y"),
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
narr = ["NARRATION SCRIPT – History of the World, Episode 35: Year 2026", "(read along with the on-screen captions; times in seconds)", ""]
for a, b, txt in SEG:
    narr.append(f"[{a:05.1f}–{b:04.1f}]  " + " ".join(w.split("|")[0] for w in txt.split()).replace("_", " "))
open(sys.argv[2], "w").write("\n".join(narr) + "\n")

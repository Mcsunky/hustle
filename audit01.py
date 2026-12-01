# 1 Dec results for the next audit block. SL=WSD4EV, MID=WYH654.
B="https://site.api.espn.com/apis/site/v2/sports/soccer/%s/scoreboard?dates=20261201"
SL=[("1–0","won",B%"afc.champions","ESPN"),("1–2","won",B%"ned.cup","ESPN"),
("4–0","won","https://www.digisport.ro/fotbal/cupa-romaniei/laurentiu-reghecampf-a-surprins-pe-toata-lumea-dupa-fcsb-csikszereda-4-0-ce-a-spus-despre-denis-alibec-4636559","Digi Sport"),
("5–1","won",B%"ned.cup","ESPN"),("1–1 (90 min)","won","https://site.api.espn.com/apis/site/v2/sports/soccer/ned.cup/summary?event=401932628","ESPN"),
("2–1","won",B%"eng.3","ESPN"),("2–2","won",B%"eng.3","ESPN"),("2–2","won",B%"eng.3","ESPN"),("2–0","won",B%"eng.1","ESPN")]
MID=[("3–0","lost",B%"eng.3","ESPN"),("0–2","won",B%"eng.3","ESPN"),("2–1","won",B%"eng.3","ESPN"),("1–0","lost",B%"ita.coppa_italia","ESPN"),("1–3 (HT 1–1)","won","https://site.api.espn.com/apis/site/v2/sports/soccer/esp.copa_del_rey/summary?event=401936406","ESPN")]
R=lambda t:'{ status: "%s", score: "%s", src: "%s", srcName: "%s" }'%(t[1],t[0],t[2],t[3])
NAMES=[("Vissel Kobe v Newcastle Jets","Home Win","1.12"),("RKC Waalwijk v Cambuur","Over 1.5 Goals","1.11"),("FCSB v Csíkszereda","Home Win","1.21"),("NAC Breda v Genemuiden","Home Win","1.20"),("Willem II v Excelsior","Over 1.5 Goals","1.21"),("Leyton Orient v Peterborough","Over 1.5 Goals","1.18"),("Barnsley v Wycombe","Over 1.5 Goals","1.16"),("Plymouth v Bromley","Double Chance 1X","1.12"),("Coventry v Ipswich","Over 1.5 Goals","1.21")]
LESSONS=["SLATE LANDED AGAIN: WSD4EV went 9 of 9 at 4.05, two Slates in a row. Plymouth 2–2 Bromley shows why 1X beats a straight win when the draw is the main danger, and Willem II 1–1 after 90 minutes was just enough for Over 1.5. The proven model (home wins/1X plus Over 1.5) is working.",
"Medium WYH654 went 3 of 5. Leicester failed to score in a 3–0 defeat, the third away-to-score loss (after Copenhagen and Brugge), so away-to-score is now banned in practice. Inter won only 1–0 with a rotated cup XI, so team Over 1.5 is risky when a side rotates for a cup game."]

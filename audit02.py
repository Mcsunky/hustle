# 2 Dec results for the next audit block. SL=M50WLG, MID=WZR4BT.
B="https://site.api.espn.com/apis/site/v2/sports/soccer/%s/scoreboard?dates=20261202"
SL=[("3–0","won",B%"ned.cup","ESPN"),("2–2","won","https://www.fotmob.com/matches/beitar-jerusalem-vs-maccabi-haifa/2sc322","FotMob"),
("1–2","won","https://www.fotmob.com/matches/lugano-vs-st-gallen/2pdud9","FotMob"),("2–1","won",B%"eng.1","ESPN"),("2–0","won",B%"eng.1","ESPN"),
("1–1","won",B%"eng.1","ESPN"),("4–1","won",B%"sco.1","ESPN")]
MID=[("1–0","won","https://www.fotmob.com/matches/aek-athens-vs-asteras-tripolis/1ttiuk4","FotMob"),("3–3 (90 min)","won","https://site.api.espn.com/apis/site/v2/sports/soccer/ger.dfb_pokal/summary?event=401932936","ESPN"),
("0–4","lost",B%"esp.1","ESPN"),("2–1","won",B%"eng.1","ESPN"),("1–2","won","https://site.api.espn.com/apis/site/v2/sports/soccer/ger.dfb_pokal/summary?event=401932918","ESPN"),
("0–2 (HT 0–0)","won","https://site.api.espn.com/apis/site/v2/sports/soccer/ita.coppa_italia/summary?event=401912495","ESPN"),("0–0","lost",B%"eng.1","ESPN"),
("2–1","won",B%"eng.1","ESPN"),("2–1","won",B%"esp.1","ESPN")]
R=lambda t:'{ status: "%s", score: "%s", src: "%s", srcName: "%s" }'%(t[1],t[0],t[2],t[3])
NAMES=[("Heerenveen v De Treffers","Home Win","1.19"),("Maccabi Haifa v Beitar Jerusalem","Over 1.5 Goals","1.14"),("St. Gallen v Lugano","Over 1.5 Goals","1.14"),("Liverpool v Sunderland","Home Win","1.30"),("Man City v Leeds","Over 1.5 Goals","1.19"),("Hull v Nottingham Forest","Under 3.5 Goals","1.37"),("Hearts v Aberdeen","Over 1.5 Goals","1.18")]
LESSONS=["SLATE LANDED 3 days running: M50WLG 7/7 at 3.87 (after 8/8 and 9/9). The proven home-win + Over 1.5 model with one Under 3.5 is doing exactly its job. The Rangers-to-St Gallen swap held up (1–2).",
"Medium WZR4BT went 7 of 9: Real Sociedad 0–4 Real Madrid GG and Bournemouth 0–0 Brighton (home to score) lost. GG on a side facing an elite away attack remains shaky.",
"The 1am run on 3 Dec did not fire because the session restarted and session-only schedules were wiped. Schedules are now saved durably so they survive a restart."]

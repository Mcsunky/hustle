# 30 Nov results for the next audit block. SL=U68X26, MID=MXAUZD.
E="https://site.api.espn.com/apis/site/v2/sports/soccer/%s/scoreboard?dates=20261130"
SL=[("3–1","won","https://gazetasportal.com/dukagjini-ndal-ballkanin-3-0-kurse-drenica-mposht-vushtrrine-3-1/","Gazeta Sportal"),
("2–0","won","https://www.championat.com/football/news-6720768-ural-shinnik-rezultat-matcha-30-noyabrya-2026-schyot-2-0-20-j-tur-pari-pervoj-ligi-sezona-2026-2027.html","Championat"),
("3–1","won","https://golazo.ro/liga-2-live-etapa-15-193174","Golazo"),
("1–2","won",E%"ita.1","ESPN"),
("3–1","won","https://www.news.ro/sport/universitatea-craiova-a-invins-dinamo-scor-3-1-si-redevine-lider-in-superliga-craiovenii-au-evoluat-in-inferioritate-numerica-din-minutul-50-1922405730572026112123020325","News.ro"),
("2–1","won",E%"den.1","ESPN"),
("4–0","won",E%"por.1","ESPN"),
("1–1","won",E%"por.1","ESPN")]
MID=[("0–1","won",E%"tur.1","ESPN"),("2–1","won","https://tylkoslask.pl/miedz-legnica-polonia-bytom-wynik-30-11-2026/","TylkoŚląsk"),
("1–1 (HT 1–1)","lost",E%"tur.1","ESPN"),("2–0 (HT 1–0)","won",E%"nor.1","ESPN"),("2–1","won",E%"ita.2","ESPN"),("0–1","won",E%"ita.1","ESPN")]
R=lambda t:'{ status: "%s", score: "%s", src: "%s", srcName: "%s" }'%(t[1],t[0],t[2],t[3])
NAMES=[("KF Drenica v KF Vushtrria","Double Chance 1X","1.11"),("Ural v Shinnik Yaroslavl","Double Chance 1X","1.12"),("Chindia Târgoviște v Râmnicu Vâlcea","Home Win","1.27"),("Lecce v Atalanta","Over 1.5 Goals","1.19"),("Universitatea Craiova v Dinamo București","Double Chance 1X","1.19"),("Odense v Nordsjælland","Over 1.5 Goals","1.14"),("Benfica v Famalicão","Over 1.5 Goals","1.15"),("Casa Pia v Braga","Under 3.5 Goals","1.34")]
LESSONS=["SLATE LANDED: U68X26 won all 8 legs at 3.93, the first Slate to land since the fallback model came back. Strong 1X/home anchors (Drenica 3–1, Ural 2–0, Chindia 3–1, Craiova 3–1) plus Over 1.5 in open games (Lecce 1–2, Odense 2–1, Benfica 4–0) and one Under 3.5 (Casa Pia 1–1).",
"Medium MXAUZD went 5 of 6 and lost only on Beşiktaş 1–1 Galatasaray 2H Over 0.5: both goals came before half-time and the derby went dead after the break. That is the first 2H Over 0.5 loss (now 10 of 11). Avoid 2H Over 0.5 in tense derbies where both sides settle for a point.",
"Cutting the lowest-edge Over 1.5 (Göztepe) from the Slate and playing its Under 3.5 in the Medium worked (0–1)."]

# 28 Nov results for the next audit block. SL = UTN1HT, MID = LEH1Y6 (data.js order).
SL=[("4–0","won","https://sport.sky.de/fussball/hertha-bsc-vs-karlsruhe/spielbericht/563726","Sky DE"),
("0–1","lost","https://www.espn.com/soccer/match/_/gameId/401882796","ESPN"),
("4–2","won","https://sharjah24.ae/en/Articles/2026/11/28/a14","Sharjah24"),
("2–1","won","https://www.skysports.com/football/rangers-vs-falkirk/report/558421","Sky Sports"),
("1–2","won","https://www.espn.in/football/match/_/gameId/401874826","ESPN"),
("3–1","won","https://www.arabnews.com/saudi-pro-league/al-ahli-beat-al-taawoun-as-pusic-out-chants-ring-around-jeddah-3014422","Arab News"),
("4–0","won","https://www.ga-eagles.nl/psv-toont-zich-tegen-go-ahead-eagles-de-sterkste-in-eindhoven-4-0/","Go Ahead Eagles"),
("2–2","won","https://africa.espn.com/football/match/_/gameId/401875530","ESPN"),
("1–2","lost","https://africa.espn.com/football/match/_/gameId/401882789","ESPN")]
MID=[("3–0","won","https://www.espn.co.uk/football/match/_/gameId/401875081","ESPN"),
("0–0","won","https://www.espn.com/soccer/report/_/gameId/401884722","ESPN"),
("2–1","won","https://www.fc-union-berlin.de/en/news/union-loses-to-mainz-12-gXHBmv","Union Berlin"),
("1–2 (HT 0–1)","won","https://www.stockportcounty.com/match-report-county-1-2-leyton-orient/","Stockport County"),
("3–0","won","https://www.espn.co.uk/football/match/_/gameId/401879227","ESPN"),
("2–1","won","https://www.chicagofirefc.com/news/match-recap-chicago-fire-fc-eliminated-from-mls-cup-playoffs-with-2-1-loss-at-charlotte-fc","Chicago Fire"),
("5–0","won","https://www.espn.com/soccer/match/_/gameId/401934520","ESPN"),
("4–0","won","https://www.flashscore.co.za/news/inter-milan-genoa-serie-a-report-28-november-2026/W0Ec518U/","Flashscore"),
("2–0 (14 corners)","lost","https://www.espn.com/soccer/team-stats/_/gameId/401876387/league/fra.1","ESPN")]
R=lambda t:'{ status: "%s", score: "%s", src: "%s", srcName: "%s" }'%(t[1],t[0],t[2],t[3])
NAMES=[("Hertha v Karlsruher SC","Home Win","1.42"),("Betis v Rayo Vallecano","Double Chance 1X","1.19"),("Al Wasl v Al Dhafra","Home Win","1.22"),("Rangers v Falkirk","Over 1.5 Goals","1.12"),("Torino v Lazio","Under 3.5 Goals","1.39"),("Al Ahli v Al-Taawoun","Home Win","1.40"),("PSV v Go Ahead Eagles","Home Win","1.24"),("Cambuur v Sparta Rotterdam","Over 1.5 Goals","1.13"),("Real Madrid v Alavés","Home Win","1.14")]
LESSONS=["Slate UTN1HT went 7 of 9 and lost on Betis 1X (0–1 to Rayo, De Frutos 72') and Real Madrid (1–2 to Alavés; Bellingham sent off 86'). Both were flagged before kickoff: Betis had played in Europe midweek with 5 players out, and Madrid had just played PSV. Short-priced favourites straight after a midweek European game are the weak spot in the proven model.",
"Medium LEH1Y6 went 8 of 9 and lost only on PSG v Lorient total corners Under 9.5: PSG took 10 on their own (14 in total). Every other market landed, including both 1.50+ home wins (Frosinone 3–0, Leeds 3–0), GG, 2H Over 0.5 and Under 4.5 on a 0–0.",
"Corners have now lost on the Medium as well. Treat total-corner Unders against an elite home side as unreliable, and keep corners out unless the evidence is overwhelming."]

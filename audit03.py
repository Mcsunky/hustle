# 3 Dec results for the 4 Dec audit block. SL=WPYRS2.
B="https://site.api.espn.com/apis/site/v2/sports/soccer/%s/scoreboard?dates=20261203"
SL=[("5–2","won",B%"ned.cup","ESPN"),("1–1","won",B%"eng.1","ESPN")]
R=lambda t:'{ status: "%s", score: "%s", src: "%s", srcName: "%s" }'%(t[1],t[0],t[2],t[3])
NAMES=[("Ajax v Den Bosch","Home Win","1.11"),("Tottenham v Fulham","Double Chance 1X","1.24")]
LESSONS=["Late double WPYRS2 LANDED (Ajax 5–2, Spurs 1–1). That's 4 Slates in a row. 1X saved the Spurs leg again: the scout flagged Fulham's recent draws, and a straight home win would have lost.",
"The 1am run was lost to a session restart. Schedules are now saved durably."]

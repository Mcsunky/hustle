# 29 Nov results for the next audit block. SL=ZZ9NCP, MID=P8KVZK, MEGA=N739H3 (data.js order).
E="https://www.espn.com/soccer/match/_/gameId/"
SL=[("3–2","won","https://www.archynewsy.com/slavia-overturn-halftime-deficit-to-beat-banik-ostrava-3-2-on-konecny-own-goal/","Archynewsy"),
("2–2","won","https://www.nau.ch/sport/fussball/dezimierter-fc-luzern-erkampft-sich-gegen-lugano-22-67208251","nau.ch"),
("3–1","won",E+"401878330","ESPN"),
("2–0","won","https://www.srf.ch/sport/fussball/super-league/spaetes-2-0-gegen-st-gallen-maier-erst-torschuetze-dann-im-lattenglueck-heimsieg-fuer-thun","SRF"),
("4–0","won",E+"401932110","ESPN"),
("2–0","won",E+"401843494","ESPN"),
("1–1","won",E+"401881742","ESPN"),
("0–1","lost",E+"401875533","ESPN"),
("2–0","won",E+"401885387","ESPN")]
MID=[("1–1","won",E+"401875535","ESPN"),("0–1","lost",E+"401879231","ESPN"),("2–2 (HT 2–0)","won",E+"401884724","ESPN"),
("0–1","lost","https://www.rts.ch/sport/2026/article/super-league-young-boys-bat-sion-1-0-et-conserve-sa-2e-place-29431456.html","RTS"),
("0–4","won",E+"401884725","ESPN"),("1–0","won","https://www.teraz.sk/sport/fc-spartak-trnava-porazil-as-trencin-1/1011492-clanok.html","TASR"),
("4–1","won","https://hajduk.hr/vijest/split-hajduk--rudes-4-1/18734","Hajduk"),("7–2","won",E+"401843493","ESPN"),
("1–2 (HT 1–0)","won",E+"401884727","ESPN"),("1–0","won",E+"401883106","ESPN")]
MEGA=[("2–1","won",E+"401885042","ESPN"),("1–1","won",E+"401882787","ESPN"),("4–3","won",E+"401843495","ESPN"),("0–0","lost",E+"401881741","ESPN"),
("0–3","lost","https://kkslech.com/2026/11/29/bramki-i-skrot-z-meczu-lech-pogon-03/","Lech Poznań"),("1–2","won",E+"401879228","ESPN"),("1–2","won",E+"401876063","ESPN"),
("2–1","won",E+"401843491","ESPN"),("2–2","won",E+"401843498","ESPN"),
("2–0","won","https://legia.com/articles/sevcik-z-dubletem-i-trzy-punkty-zostaja-w-stolicy-legia-warszawa-wieczysta-krakow-2-0","Legia"),
("1–3","won",E+"401883105","ESPN"),("1–2","won",E+"401882795","ESPN"),
("2–1","won","https://ekstraklasa.org/mecz/3430d024-5d97-4f8e-ba7e-2fb0f5993ba2/jagiellonia-bialystok-radomiak-radom/relacja/","Ekstraklasa")]
R=lambda t:'{ status: "%s", score: "%s", src: "%s", srcName: "%s" }'%(t[1],t[0],t[2],t[3])
NAMES=[("Slavia Prague v Baník Ostrava","Home Win","1.23"),("Luzern v Lugano","Over 1.5 Goals","1.13"),("Hearts v Celtic","Over 1.5 Goals","1.15"),("Thun v St. Gallen","Over 1.5 Goals","1.11"),("Al Ahly v Primeiro de Agosto","Home Win","1.12"),("Brann v Kristiansund","Over 1.5 Goals","1.11"),("Salzburg v LASK","Over 1.5 Goals","1.13"),("NEC v Twente","Over 1.5 Goals","1.12"),("Porto v Sporting","Under 3.5 Goals","1.40")]
LESSONS=["Slate ZZ9NCP went 8 of 9 and lost only on NEC 0–1 Twente (Over 1.5, the scout's lowest-edge leg at +1 with 'Twente control 0-1' named as the losing path). Thun needed goals at 86' and 90+5'. Over 1.5 legs with only a +1 edge should be cut first.",
"Mega N739H3 went 11 of 13, equal to our best Mega ever (12 Nov). It lost on Ried 0–0 Hartberg (Over 2.5) and Lech 0–3 Pogoń (GG; Lech had played in the Europa League on Thursday). All 4 GG legs and 3 of 4 Over 2.5 still came in. The new weekend Mega mix (GG, Over 2.5, 1X and home wins across many leagues) works.",
"Medium P8KVZK went 8 of 10: Brighton 0–1 Newcastle (a 1.61 home win) and Sion 0–1 Young Boys (GG) lost. Home wins around 1.60 remain the weakest band."]

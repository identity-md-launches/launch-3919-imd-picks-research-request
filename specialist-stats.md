# IMD PICKS — stage 1 statistics specialist

Tier 3 request; 14 supplied fixtures; UTC throughout. Research started **2026-12-26T18:51:32Z**; source acquisition ended **2026-12-26T18:55:19Z**. This is a statistics handoff with conditional forecasts, **no reviewer verdict or betting authorization**. No other agents participated.

**Reading the evidence.** Confirmed means the cited source explicitly states a fact or designation, not that this researcher independently examined a player; “confirmed via DFO” means a secondary confirmation attributed to a reporter/team, not a directly opened original announcement. Expected means a projection; unknown means not established by accessible evidence. URLs below were read during the acquisition window unless an exact retrieval time is provided; source publication/announcement times are separate from retrieval. The Jan 24 UFC timestamp is the advertised main-card start, not a verified individual walkout time, especially for Magny–Donchenko. MMA headings preserve supplied ordering; neither athlete has home designation.

**Probabilities and markets.** Each event has one primary research candidate and a distinct alternative, plus base/adverse probabilities; these are model outputs or elicited judgments, never observed facts. Confidence is **LOW** for every selection because the models have no out-of-sample calibration and important inputs remain uncertain. Half-point thresholds are analytical reference lines in common market families, **not verified sportsbook offers**. Selection prioritizes the clearest statistical mechanism across winner, handicap, total and team-total families; it does not claim an exhaustive or optimal search across all player props. Prices: **not observed** for every selected market; no executable quote, bookmaker, jurisdiction or settlement rule was verified. Incidental lines embedded in previews/API responses were excluded from model inputs; this was not a blinded experiment. No NHL BTTS is used.

**Method and shrinkage.** Offline calculations are in [research/model.py](research/model.py), with factual input excerpts in [research/inputs.json](research/inputs.json) and full precision outputs in [research/probabilities.json](research/probabilities.json). Recent form = sum(last-five scoring margin + opponent season strength)/(5+20), in goals or points/game; opponent strength is season xG differential/game for hockey and scoring differential/game for NFL/NBA. This is a partial opponent adjustment, not a full schedule-strength fit, and uses current opponent strength rather than strength known at each past game. NHL shootout deciding goals are removed from the form margin. Season averages receive 20 neutral pseudo-games for hockey/basketball and eight for football; recent form is only a small correction. NHL all-situation xG attack and opposing defense rates are combined multiplicatively, with a small assumed home advantage and goalie GSAx/60 shrunk by twenty neutral games. PP/PK and 5v5 data diagnose the matchup; they are not separately added again to all-situation xG. NHL probabilities enumerate independent Poisson goals, split regulation ties 50/50, and add a deciding goal for totals/team totals. Independent goals, equal overtime ability, finishing regression, travel, empty-net effects and score effects are substantial limitations.

NFL/NBA points use shrunk offense versus opposing points allowed, recent-form correction and assumed home advantages of 1.5/2 points; NFL margin/total standard deviations are assumed 13.5/14, NBA 12/17. These are sensitivity baselines, not EPA- or possession-fitted models. Known SF absences and Detroit's existing rotation receive only a residual 1.5-point offensive adjustment because absences already affect observed form. Adverse point/goal shifts below are **stress assumptions**, not measured player values or forecasts of an injury occurring. The adverse scenario is explicitly defined per event and need not reduce both candidates' probabilities. MMA probabilities are transparent analyst judgments: Brady base = .55×.70 + .45×.35, adverse = .35×.65 + .65×.30, representing control versus striking regimes; the other MMA probabilities are elicited survival/winner assumptions, not a fitted model. Small UFC samples and high submission totals are not transferred unchanged between opponents; displayed career rates are raw, with qualitative opponent adjustment only, and there is no numeric opponent-adjusted UFC fit.

**Hockey source key.** Tables use ¹[MoneyPuck teams](https://moneypuck.com/moneypuck/playerData/seasonSummary/2026/regular/teams.csv) and [goalies](https://moneypuck.com/moneypuck/playerData/seasonSummary/2026/regular/goalies.csv), downloaded during 18:53–18:54Z; ²the event-specific ESPN statistics URL; ³[DFO starter status](https://www.dailyfaceoff.com/starting-goalies/2026-12-26), read 18:54–18:55Z. GSAx = expected goals against minus goals allowed, all situations; appearances are not starts. The 5v5 share is calculated from unrounded xGF/(xGF+xGA), rather than a rounded displayed share. Cumulative game counts match the ESPN pregame counts; the CSV does not independently certify a last-update timestamp. Public NHL statistical APIs returned 403; the [official league lineup fallback](https://www.nhl.com/news/nhl-lineup-projections-2026-27-season), read 18:52–18:53Z, contains projections, not universal starter confirmation. Injury lists are non-exhaustive and final roster/travel effects remain unknown.

**Reviewer arithmetic reserved for later.** Implied probability = 1/decimal odds; binary EV = p×odds−1. With pushes/halves: EV = win×(odds−1) + halfWin×(odds−1)/2 − halfLoss/2 − loss. No EV or BET calculation without a verified price/rule and a complete outcome split; NFL modeled draws are reported separately; the draw proxy is discretized normal mass near zero, not a validated regular-season overtime model. Only a later reviewer may assign HIGH PROBABILITY (p≥.65, EV≥+1%) or BEST VALUE (p≥.40, EV≥+3%) after verifying odds/rules and data quality; otherwise its label is FORECAST ONLY. No label is assigned here and no outcome is guaranteed.

## 1. Sean Brady vs Gabriel Bonfim

Supplied start (team events API-checked; UFC card-level only): **2027-01-24T01:00Z** · ESPN ID **401934437** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: Sean Brady winner | 54% | 42% | not observed |
| Alternative: Fight over 1.5 rounds | 73% | 62% | not observed |

Scenario assumptions: Base: Brady healthy enough to sustain repeated entries and control; adverse: diminished entry/cardio effectiveness after an incompletely verified camp, with more striking exchanges and earlier-finish risk; both weight cuts and current medical clearance unknown.

Status/source: card confirmed by [official UFC event](https://www.ufc.com/event/ufc-fight-night-january-23-2027) and [official announcement](https://www.ufc.com/news/exciting-welterweight-tilt-between-5-sean-brady-and-6-gabriel-bonfim-headlines-first-meta-apex) (search-index evidence read 18:51–18:52Z); fighter statistics read 18:53–18:55Z. Opponent/form context: Brady’s Buckley decision on May 9 followed a first-round Morales stoppage loss; his Edwards submission and Bonfim’s five-round Muhammad decision on June 6 are more relevant grappling/cardio evidence than early finishes of lower-level opposition. Both have months of scheduled recovery, not confirmed uninterrupted camps. UFC card tiles incorrectly mark some past losses “Win”; narrative result text takes precedence. Displayed takedown-accuracy fields are inconsistent with counts and excluded. Reach/pace do not establish current cardio, and no January weigh-in or medical clearance exists in this evidence.

Evidence: [UFC Brady](https://www.ufc.com/athlete/sean-brady?language_content_entity=en) lists 4.08 significant strikes landed/2.77 absorbed per minute, 3.58 takedowns per 15 minutes, 87% takedown defense and 72-inch reach, while [UFC Bonfim](https://www.ufc.com/athlete/gabriel-bonfim) lists 4.76/3.61, 2.57 takedowns, 79% defense and 72.5-inch reach, supporting a control-led Brady route rather than treating Bonfim’s 13 submissions as equivalent wrestling evidence. Risk: Bonfim’s five-round Muhammad decision and [recent official interview](https://www.ufc.com.br/news/gabriel-bonfim-faz-planos-para-tornar-desafiante-numero-um-2027) support improved pacing since Dalby, whereas current weight-cut health and Brady’s camp readiness remain unknown, so the adverse control regime reverses the winner lean.

## 2. Neil Magny vs Daniil Donchenko

Supplied start (team events API-checked; UFC card-level only): **2027-01-24T01:00Z** · ESPN ID **401937494** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: Daniil Donchenko winner | 60% | 48% | not observed |
| Alternative: Fight over 1.5 rounds | 66% | 76% | not observed |

Scenario assumptions: Base: Donchenko maintains striking range; adverse: Magny consistently gets to clinch/control, reducing Donchenko win probability while lengthening the fight; current camp, medical clearance and weight cuts unknown.

Status/source: matchup confirmed in [official announcement](https://www.ufc.com/news/exciting-welterweight-tilt-between-5-sean-brady-and-6-gabriel-bonfim-headlines-first-meta-apex) (18:51–18:52Z index); [Magny profile](https://www.ufc.com/athlete/neil-magny) and [Donchenko profile](https://www.ufc.com/athlete/daniil-donchenko) downloaded 18:54:23Z. Narrative histories: Magny TKO over Brahimaj Aug 15 after an Amosov submission loss; Donchenko decisions over Morono/Soriano and stoppages over Sezinando/Berggren. UFC tiles mislabel Magny–Amosov as a win, so narrative result is used. Magny 39 versus Donchenko 25 is descriptive, not an automatic age penalty. Career takedown defense: Magny 56%, Donchenko 67%; matchup-specific wrestling defense, current camp interruptions and weigh-in data unknown.

Evidence: [UFC Magny](https://www.ufc.com/athlete/neil-magny) shows 80-inch reach, 3.39/2.41 significant strikes per minute and 2.13 takedowns per 15 minutes versus [UFC Donchenko](https://www.ufc.com/athlete/daniil-donchenko) at 71 inches, 7.14/2.14 and 0.37, making Donchenko’s striking pressure the base path while treating Magny’s elite-opponent losses differently from Donchenko’s wins over less-established opposition. Risk: Donchenko’s four listed UFC results are a small sample against different opposition, and two full-distance decisions establish some three-round experience but not proven cardio under Magny’s clinch pressure; neither fighter’s current weight cut or medical status is confirmed.

## 3. Tampa Bay Lightning vs Florida Panthers

Supplied start (team events API-checked; UFC card-level only): **2026-12-26T23:00Z** · ESPN ID **401892994** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: Game under 6.5 goals | 55% | 57% | not observed |
| Alternative: Florida winner including OT/SO | 50% | 56% | not observed |

Scenario assumptions: Base: expected goalie pair and Hagel returns; adverse: Hagel cannot contribute at expected level, Tampa goal mean −0.25 and Florida +0.10.

| Team | Games | 5v5 xGF share¹ | PP / PK² | Goalie; source status³ | GSAx / appearances¹ | Listed last-five W–L | Adjusted recent form |
|---|---:|---:|---:|---|---:|---|---:|
| TBL | 37 | 53.8% | 18.8% / 77.9% | Andrei Vasilevskiy; expected | +6.03 / 26 | 2–3 | -0.14 goals/game |
| FLA | 37 | 49.5% | 23.3% / 82.4% | Jacob Markstrom; confirmed | +8.52 / 23 | 2–3 | -0.05 goals/game |

Rest confirmed from listed game dates: TBL: 95 hours between scheduled starts; FLA: 119 hours between scheduled starts; neither on a back-to-back.

Personnel: TBL Gourde/Geekie/Holmberg/Lilleberg unavailable in API; Hagel expected return in newer official league update; late Florida changes unknown.

Attribution: [ESPN summary/statistics](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892994); retrieved 2026-12-26T18:52:20Z; shared hockey sources/status definitions above.

Evidence: The shrunk matchup is effectively even on the winner, making the modest under lean more supportable than a strong side claim, while Florida’s 23.3% PP versus Tampa’s 77.9% PK supplies the main scoring counterweight. Risk: [Florida preview](https://www.nhl.com/panthers/news/preview-panthers-return-from-break-with-rivalry-game-vs-lightning) treats Hagel as a possible return and the newer league update expects him back, so his contribution and the unconfirmed Tampa starter can move both forecasts.

## 4. New Jersey Devils vs Buffalo Sabres

Supplied start (team events API-checked; UFC card-level only): **2026-12-27T00:00Z** · ESPN ID **401892996** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: New Jersey +1.5 goals | 78% | 71% | not observed |
| Alternative: New Jersey winner including OT/SO | 56% | 47% | not observed |

Scenario assumptions: Base: Hellebuyck/Ellis; adverse: Buffalo sustains its surge and New Jersey finishing regresses faster, NJ −0.25 goals/Buffalo +0.30.

| Team | Games | 5v5 xGF share¹ | PP / PK² | Goalie; source status³ | GSAx / appearances¹ | Listed last-five W–L | Adjusted recent form |
|---|---:|---:|---:|---|---:|---|---:|
| NJD | 38 | 53.9% | 20.8% / 74.5% | Connor Hellebuyck; confirmed | +7.84 / 21 | 2–3 | +0.01 goals/game |
| BUF | 37 | 50.5% | 14.2% / 75.4% | Colten Ellis; expected | +1.86 / 14 | 5–0 | +0.26 goals/game |

Rest confirmed from listed game dates: NJD: 96 hours between scheduled starts; BUF: 96 hours between scheduled starts; neither on a back-to-back.

Personnel: NJD injury-feed absences listed in the input snapshot; BUF Luukkonen and multiple skaters unavailable; no claim that a rehab skate equals return clearance.

Attribution: [ESPN summary/statistics](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892996); retrieved 2026-12-26T18:52:20Z; shared hockey sources/status definitions above.

Evidence: New Jersey’s season chance-generation edge supports the +1.5 cushion and its distinct outright alternative, while Buffalo’s five listed wins produce positive opponent-adjusted form without being allowed to replace the season baseline. Risk: Ellis is expected rather than confirmed, Buffalo’s injuries complicate PK/depth estimates, and a continuation of the Sabres’ recent finishing erases the small outright edge in the stress case.

## 5. Toronto Maple Leafs vs Montreal Canadiens

Supplied start (team events API-checked; UFC card-level only): **2026-12-27T00:00Z** · ESPN ID **401892997** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: Montreal +1.5 goals | 79% | 73% | not observed |
| Alternative: Montreal winner including OT/SO | 58% | 50% | not observed |

Scenario assumptions: Base: Stolarz/Dobes and listed absences; adverse: Toronto finishing rebounds and Montreal depth absences matter more, TOR +0.30/MTL −0.20 goals.

| Team | Games | 5v5 xGF share¹ | PP / PK² | Goalie; source status³ | GSAx / appearances¹ | Listed last-five W–L | Adjusted recent form |
|---|---:|---:|---:|---|---:|---|---:|
| TOR | 39 | 47.3% | 23.5% / 79.5% | Anthony Stolarz; expected | +3.66 / 19 | 0–5 | -0.39 goals/game |
| MTL | 38 | 51.9% | 16.7% / 78.2% | Jakub Dobes; confirmed | -4.74 / 15 | 3–2 | +0.21 goals/game |

Rest confirmed from listed game dates: TOR: 96 hours between scheduled starts; MTL: 96 hours between scheduled starts; neither on a back-to-back.

Personnel: MTL Demidov out, Guhle on IR; Toronto Tanev availability unresolved by the selected injury feed.

Attribution: [ESPN summary/statistics](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892997); retrieved 2026-12-26T18:52:20Z; shared hockey sources/status definitions above.

Evidence: Montreal’s stronger five-on-five chance share and positive adjusted recent form support the +1.5 cushion more robustly than an outright win against Toronto’s winless listed five-game stretch. Risk: Demidov and Guhle are listed out, Dobes has negative season GSAx, and a Toronto scoring rebound makes the outright alternative approximately even in the adverse case.

## 6. Pittsburgh Penguins vs Carolina Hurricanes

Supplied start (team events API-checked; UFC card-level only): **2026-12-27T00:00Z** · ESPN ID **401892999** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: Carolina winner including OT/SO | 73% | 64% | not observed |
| Alternative: Pittsburgh team total under 2.5 | 54% | 45% | not observed |

Scenario assumptions: Base: Silovs/Kochetkov with Pittsburgh absences; adverse: Carolina goalie/defensive edge weaker than expected, PIT +0.35/CAR −0.30 goals.

| Team | Games | 5v5 xGF share¹ | PP / PK² | Goalie; source status³ | GSAx / appearances¹ | Listed last-five W–L | Adjusted recent form |
|---|---:|---:|---:|---|---:|---|---:|
| PIT | 37 | 51.6% | 16.7% / 79.6% | Arturs Silovs; confirmed | -5.05 / 21 | 3–2 | +0.13 goals/game |
| CAR | 36 | 59.5% | 25.0% / 84.4% | Pyotr Kochetkov; expected | +11.70 / 21 | 3–2 | +0.28 goals/game |

Rest confirmed from listed game dates: PIT: 96 hours between scheduled starts; CAR: 117 hours between scheduled starts; neither on a back-to-back.

Personnel: PIT Girard/Rakell/Lizotte unavailable, Malkin feed day-to-day but newer league update says he will miss this game; Carolina API lists no injuries, not proof all players are healthy.

Attribution: [ESPN summary/statistics](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401892999); retrieved 2026-12-26T18:52:20Z; shared hockey sources/status definitions above.

Evidence: Carolina’s season chance share, stronger PP/PK and positive goalie GSAx support the outright primary despite both teams winning three of their listed five games, while Pittsburgh’s depleted scoring depth supports its under-2.5 alternative. Risk: Pittsburgh’s opponent-adjusted recent form remains positive and [Carolina preview](https://www.nhl.com/hurricanes/news/topic/press-releases/preview-december-26-vs-pittsburgh) leaves the goalie choice open, so weaker-than-assumed Carolina goaltending materially reduces both probabilities.

## 7. Winnipeg Jets vs Minnesota Wild

Supplied start (team events API-checked; UFC card-level only): **2026-12-27T00:00Z** · ESPN ID **401893001** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: Minnesota winner including OT/SO | 63% | 54% | not observed |
| Alternative: Game under 6.5 goals | 53% | 52% | not observed |

Scenario assumptions: Base: Skinner/Wallstedt; adverse: Wallstedt or Minnesota defensive play remains below baseline, WPG +0.30/MIN −0.30 goals.

| Team | Games | 5v5 xGF share¹ | PP / PK² | Goalie; source status³ | GSAx / appearances¹ | Listed last-five W–L | Adjusted recent form |
|---|---:|---:|---:|---|---:|---|---:|
| WPG | 39 | 48.0% | 22.1% / 75.9% | Stuart Skinner; expected | +5.01 / 26 | 3–2 | -0.02 goals/game |
| MIN | 39 | 54.8% | 24.0% / 73.8% | Jesper Wallstedt; confirmed | +7.38 / 32 | 3–2 | -0.15 goals/game |

Rest confirmed from listed game dates: WPG: 95 hours between scheduled starts; MIN: 95 hours between scheduled starts; neither on a back-to-back.

Personnel: WPG Vilardi/Daws/DeMelo on IR, Koepke out; MIN Trenin on IR; Salomonsson day-to-day in feed, final return status unknown in the selected injury feed.

Attribution: [ESPN summary/statistics](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401893001); retrieved 2026-12-26T18:52:20Z; shared hockey sources/status definitions above.

Evidence: Minnesota’s season chance edge supports a restrained home lean after shrinking its 3–9 loss, with opponent-adjusted recent form correctly warning that the Wild’s latest five results were weaker than the season profile. Risk: Wallstedt’s recent struggles, Winnipeg’s returning personnel and Minnesota’s 73.8% PK limit confidence, and the total is close to even in both scenarios.

## 8. Vancouver Canucks vs Calgary Flames

Supplied start (team events API-checked; UFC card-level only): **2026-12-27T03:00Z** · ESPN ID **401893002** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: Calgary winner including OT/SO | 55% | 46% | not observed |
| Alternative: Vancouver team total under 3.5 | 60% | 54% | not observed |

Scenario assumptions: Base: Merilainen/Wolf and listed Vancouver absences; adverse: Calgary finishing remains poor and Vancouver converts more chances, VAN +0.30/CGY −0.30 goals.

| Team | Games | 5v5 xGF share¹ | PP / PK² | Goalie; source status³ | GSAx / appearances¹ | Listed last-five W–L | Adjusted recent form |
|---|---:|---:|---:|---|---:|---|---:|
| VAN | 39 | 40.7% | 20.5% / 59.5% | Leevi Merilinen; expected | -7.36 / 27 | 2–3 | -0.06 goals/game |
| CGY | 38 | 45.3% | 18.8% / 82.5% | Dustin Wolf; confirmed | -3.14 / 23 | 0–5 | -0.45 goals/game |

Rest confirmed from listed game dates: VAN: 121 hours between scheduled starts; CGY: 98 hours between scheduled starts; neither on a back-to-back.

Personnel: VAN Pettersson out and DeBrusk/Chytil/Buium on IR; CGY Parekh out and Bahl on IR; no late clearance established.

Attribution: [ESPN summary/statistics](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401893002); retrieved 2026-12-26T18:52:20Z; shared hockey sources/status definitions above.

Evidence: Calgary has the less-poor season chance profile and a home setting against Vancouver’s listed forward absences, but its five listed losses keep the side lean narrow and favor a separate Vancouver scoring ceiling thesis. Risk: Calgary’s finishing weakness and both goalies’ negative GSAx leave substantial upside for scoring, so neither the last head-to-head result nor Vancouver’s latest win is extrapolated at full weight.

## 9. Utah Mammoth vs Los Angeles Kings

Supplied start (team events API-checked; UFC card-level only): **2026-12-27T03:00Z** · ESPN ID **401893003** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: Utah +1.5 goals | 73% | 64% | not observed |
| Alternative: Game under 6.5 goals | 51% | 50% | not observed |

Scenario assumptions: Base: Vejmelka/Forsberg; adverse: Vejmelka struggles or Kings depth improves, UTA −0.25/LAK +0.35 goals.

| Team | Games | 5v5 xGF share¹ | PP / PK² | Goalie; source status³ | GSAx / appearances¹ | Listed last-five W–L | Adjusted recent form |
|---|---:|---:|---:|---|---:|---|---:|
| UTA | 39 | 54.7% | 25.8% / 74.6% | Karel Vejmelka; expected | -4.66 / 27 | 2–3 | -0.14 goals/game |
| LAK | 35 | 50.0% | 25.5% / 74.0% | Anton Forsberg; expected | -1.48 / 15 | 2–3 | +0.06 goals/game |

Rest confirmed from listed game dates: UTA: 121 hours between scheduled starts; LAK: 98 hours between scheduled starts; neither on a back-to-back.

Personnel: LAK Kuemper on IR, Fiala day-to-day/personal; UTA Carcone/Lamoureux on IR; final Fiala availability unknown.

Attribution: [ESPN summary/statistics](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401893003); retrieved 2026-12-26T18:52:20Z; shared hockey sources/status definitions above.

Evidence: Utah’s stronger five-on-five chance share supports a +1.5 cushion while the modeled outright matchup remains even, and the alternative under is only a weak baseline lean rather than a high-confidence scoring claim. Risk: Both expected goalies are unconfirmed, Fiala’s personal absence is unresolved, and two strong power plays face sub-75% penalty kills, directly threatening the total thesis.

## 10. Vegas Golden Knights vs San Jose Sharks

Supplied start (team events API-checked; UFC card-level only): **2026-12-27T03:00Z** · ESPN ID **401893004** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: Vegas winner including OT/SO | 59% | 49% | not observed |
| Alternative: Vegas team total over 2.5 | 70% | 64% | not observed |

Scenario assumptions: Base: Hill/Nedeljkovic; adverse: Vegas uncertain personnel and sustained San Jose finishing narrow the gap, VGK −0.30/SJS +0.30 goals.

| Team | Games | 5v5 xGF share¹ | PP / PK² | Goalie; source status³ | GSAx / appearances¹ | Listed last-five W–L | Adjusted recent form |
|---|---:|---:|---:|---|---:|---|---:|
| VGK | 38 | 52.4% | 28.8% / 79.4% | Adin Hill; expected | +6.27 / 19 | 1–4 | -0.05 goals/game |
| SJS | 40 | 47.0% | 23.7% / 69.4% | Alex Nedeljkovic; expected | -2.29 / 16 | 5–0 | +0.30 goals/game |

Rest confirmed from listed game dates: VGK: 96 hours between scheduled starts; SJS: 96 hours between scheduled starts; neither on a back-to-back.

Personnel: SJS Askarov on IR; Misa/Stenberg day-to-day; VGK Andersson/Olofsson day-to-day and Howden on IR; final skater availability unknown.

Attribution: [ESPN summary/statistics](https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/summary?event=401893004); retrieved 2026-12-26T18:52:20Z; shared hockey sources/status definitions above.

Evidence: Vegas’ stronger season chance profile and 28.8% PP against San Jose’s 69.4% PK support its outright and team-total alternatives despite the Sharks winning all five listed recent games. Risk: San Jose’s positive opponent-adjusted recent form is real counterevidence, both starters are unconfirmed and Vegas’ defensive availability can make the game far closer than the season baseline suggests.

## 11. Cincinnati Bengals vs Indianapolis Colts

Supplied start (team events API-checked; UFC card-level only): **2026-12-26T21:30Z** · ESPN ID **401873145** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: Cincinnati winner | 53% | 38% | not observed |
| Alternative: Game under 47.5 points | 52% | 60% | not observed |

Scenario assumptions: Base: Burrow starts with normal effectiveness; adverse: ribs/limited run support reduce Cincinnati efficiency, CIN −4/IND +1 points.

| Team | Season points for / allowed per game¹ | Listed last five W–L | Adjusted recent form | Last listed game UTC |
|---|---:|---|---:|---|
| CIN | 26.9 / 22.6 | 2–3 | -0.88 points/game | 2026-12-20T18:00Z |
| IND | 20.1 / 25.1 | 2–3 | -1.17 points/game | 2026-12-20T18:00Z |

QB expected: Burrow / Anthony Richardson; starter availability still subject to inactives. Line matchup: Indianapolis Grover Stewart/CJ Allen on IR and Walley out in API; depleted interior/secondary is a favorable passing context, not a measured pressure advantage. Comparable current pressure rate: not observed. Both last played Dec 20: six-calendar-day turnaround. Weather: Lucas Oil retractable-roof status not verified from an official club source; base assumes sheltered conditions, no weather adjustment.

Attribution: ¹[ESPN standings](https://site.api.espn.com/apis/v2/sports/football/nfl/standings?season=2026), retrieved 18:54:23Z; [fixture/form/injury API](https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary?event=401873145), 18:52:20Z. Official injury reports and NFL capsules read 18:52–18:55Z; EPA pages read 18:54–18:55Z, **secondary calculations with provider-specific filters, not independently reconstructed nflverse data**. Raw scoring ranks, sacks and EPA are different measures and are not substituted for each other. Modeled regular-season draw probability: base 3%, adverse 3%; moneyline settlement unknown, no EV.

Evidence: [NFL capsules, page 5](https://media.nfl.com/content/dam/communications/football-communications/2026/capsules/Week%2016%20Capsules.pdf) has Cincinnati at 26.9 scoring points/game versus Indianapolis at 20.1, while the [secondary EPA table](https://www.sportshawk.pro/articles/2026_week_16_bengals_at_colts) reports offensive EPA/play +0.099 versus −0.077, supporting a passing-led Cincinnati route but only a slight win lean in the conservative points model. Risk: [official injury report](https://www.bengals.com/news/week-16-2026-injury-report-colts-bengals) leaves Burrow without a game designation despite limited ribs practices and Brown questionable, while Indianapolis’ rushing matchup and Cincinnati’s poor recent adjusted form can invalidate both the side and a simplistic low-total thesis.

## 12. Washington Commanders vs Minnesota Vikings

Supplied start (team events API-checked; UFC card-level only): **2026-12-27T01:00Z** · ESPN ID **401873147** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: Minnesota winner | 58% | 70% | not observed |
| Alternative: Game under 44.5 points | 55% | 49% | not observed |

Scenario assumptions: Base: normal QB availability and Minnesota defensive strength; adverse to Washington: Daniels struggles against pressure/turnovers, WAS −1/MIN +3 points; the alternative under can weaken on short fields.

| Team | Season points for / allowed per game¹ | Listed last five W–L | Adjusted recent form | Last listed game UTC |
|---|---:|---|---:|---|
| WSH | 22.0 / 23.4 | 3–2 | -0.48 points/game | 2026-12-20T18:00Z |
| MIN | 19.9 / 16.3 | 3–2 | +0.51 points/game | 2026-12-21T01:20Z |

QB expected: Jayden Daniels / Kirk Cousins; no QB game-day limitation established by the official final report. Line matchup: Minnesota allowed seven sacks in its latest game per ESPN/AP preview; Washington 26 sacks and Minnesota 48 in official capsules are sack totals, not pressure rates. Comparable current pressure rate: not observed. Both last played Dec 20 local: six-calendar-day turnaround. Weather: U.S. Bank enclosed venue; no outdoor wind adjustment, game-day operations not independently checked.

Attribution: ¹[ESPN standings](https://site.api.espn.com/apis/v2/sports/football/nfl/standings?season=2026), retrieved 18:54:23Z; [fixture/form/injury API](https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary?event=401873147), 18:52:20Z. Official injury reports and NFL capsules read 18:52–18:55Z; EPA pages read 18:54–18:55Z, **secondary calculations with provider-specific filters, not independently reconstructed nflverse data**. Raw scoring ranks, sacks and EPA are different measures and are not substituted for each other. Modeled regular-season draw probability: base 3%, adverse 3%; moneyline settlement unknown, no EV.

Evidence: [NFL capsules, page 6](https://media.nfl.com/content/dam/communications/football-communications/2026/capsules/Week%2016%20Capsules.pdf) shows Minnesota allowing 16.3 points/game and [secondary matchup table](https://www.profootballrankings.com/2026/games/16/washington-commanders-vs-minnesota-vikings) gives adjusted defensive EPA/play −0.047 versus Washington’s adjusted offense −0.005, supporting Minnesota and a separate modest under lean. Risk: [official injury report](https://www.vikings.com/news/injury-report-commanders-week-16-2026-nfl-season) rules out Van Noy and Oliver and lists Pierre questionable, while short fields from pressure-induced turnovers can strengthen the home side yet defeat the under.

## 13. San Francisco 49ers vs Kansas City Chiefs

Supplied start (team events API-checked; UFC card-level only): **2026-12-27T21:25Z** · ESPN ID **401873153** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: San Francisco +3.5 points | 56% | 42% | not observed |
| Alternative: Game under 44.5 points | 50% | 53% | not observed |

Scenario assumptions: Base: Purdy/Mahomes start with known SF absences, Humphrey availability unresolved; adverse to SF: replacement protection/receiver performance fails, SF −3/KC +2 points; weather held at latest forecast.

| Team | Season points for / allowed per game¹ | Listed last five W–L | Adjusted recent form | Last listed game UTC |
|---|---:|---|---:|---|
| SF | 30.5 / 19.9 | 5–0 | +2.73 points/game | 2026-12-18T01:15Z |
| KC | 24.1 / 17.1 | 2–3 | +0.91 points/game | 2026-12-22T01:15Z |

QB expected: Brock Purdy / Patrick Mahomes; neither designated out in consulted reports, final inactives unknown. Line matchup: Puni out and KC center Creed Humphrey questionable; ESPN/AP reports Jones and Karlaftis with 7.5 sacks each since Week 9, not comparable pressure-rate evidence. Comparable current pressure rate: not observed. SF last played Dec 17 local, KC Dec 21: ten versus six calendar days before Sunday. Weather: NOAA 15:00 CST forecast for kickoff hour 45°F, 0 mph, 0% precipitation, issued 18:26:32Z Dec 26 and retrieved 18:55:19Z; gust field not supplied, unexpected wind remains a gap.

Attribution: ¹[ESPN standings](https://site.api.espn.com/apis/v2/sports/football/nfl/standings?season=2026), retrieved 18:54:23Z; [fixture/form/injury API](https://site.api.espn.com/apis/site/v2/sports/football/nfl/summary?event=401873153), 18:52:20Z. Official injury reports and NFL capsules read 18:52–18:55Z; EPA pages read 18:54–18:55Z, **secondary calculations with provider-specific filters, not independently reconstructed nflverse data**. Raw scoring ranks, sacks and EPA are different measures and are not substituted for each other. [NOAA hourly source](https://api.weather.gov/gridpoints/EAX/47,49/forecast/hourly); current forecast held fixed in both scenarios. Modeled regular-season draw probability: base 3%, adverse 3%; moneyline settlement unknown, no EV.

Evidence: [NFL capsules, page 14](https://media.nfl.com/content/dam/communications/football-communications/2026/capsules/Week%2016%20Capsules.pdf) pits San Francisco’s 30.5 points/game against Kansas City’s 17.1 allowed, while [secondary EPA table](https://www.sportshawk.pro/articles/2026_week_16_49ers_at_chiefs) shows SF/KC offensive EPA/play +0.185/+0.102 and defensive EPA/play −0.037/−0.068, supporting the handicap cushion more than an outright SF claim after adjusting for opponent quality and home field. Risk: [official SF report](https://www.49ers.com/news/evans-lenoir-puni-and-samuel-sr-ruled-out-vs-chiefs-practice-report-sfvskc) rules out Evans, Samuel, Puni and Lenoir, Humphrey remains questionable in the ESPN feed, and the NOAA forecast is conditional weather evidence rather than a guarantee of game-time wind.

## 14. Detroit Pistons vs Chicago Bulls

Supplied start (team events API-checked; UFC card-level only): **2026-12-27T01:00Z** · ESPN ID **401910192** · Confidence **LOW**.

| Candidate | Base p | Adverse p | Price |
|---|---:|---:|---|
| Primary: Game under 228.5 points | 58% | 49% | not observed |
| Alternative: Chicago winner including OT | 58% | 81% | not observed |

Scenario assumptions: Base: known Detroit absences and current rotation; adverse to under: faster pace and better Chicago conversion, DET −2/CHI +6 points; this is an efficiency/rotation stress, not an assumed new injury.

Status: [official report at 15:15Z](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-26_10_15AM.pdf) read 18:52–18:55Z has Cunningham/Duren/Prince out; later ESPN feed at 17:38–17:50Z has Chicago Wilson/Williams/Smith out and Essengue day-to-day, whereas the earlier official report has Wilson questionable. This is a **source conflict**, not confirmed final availability. Rotation: Cunningham 34.8 minutes/30.3% usage absent; secondary last-ten rotation shows John Collins 26.1 minutes and Paul Reed 24.3, descriptive rather than promised minutes. Final starters and minutes limits unknown. Both last played Dec 23 local, with two full off-days and no current back-to-back; Detroit has a next-day Portland fixture in its NBA schedule. [Form/injuries/statistics API](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/summary?event=401910192), retrieved 18:52:20Z; [standings](https://site.api.espn.com/apis/v2/sports/basketball/nba/standings?season=2027), 18:54:23Z; [secondary pace/rotation data](https://fivevsfive.com/game/det-vs-chi-2026-12-26) read 18:53–18:55Z. Opponent-adjusted recent form DET -0.42, CHI +2.06 points/game; official current possession-rating download not established, so secondary ratings inform context rather than replacing the reproducible points baseline.

Evidence: [secondary possession table](https://fivevsfive.com/game/det-vs-chi-2026-12-26) contrasts Detroit/Chicago pace 98.7/103.6, offensive ratings 111.9/111.1 and defensive ratings 109.0/113.9, while the [official 15:15Z injury report](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-26_10_15AM.pdf) confirms Cunningham and Duren out, supporting a cautious under with Chicago winner as a separate alternative. Risk: Chicago’s faster style and rotation uncertainty can lift scoring, secondary rating providers disagree on cutoffs/definitions, and the adverse pace/conversion scenario weakens the under even as Chicago’s win probability increases.

## Agent

Role: stage 1 statistics specialist, single assistant. Model identity: GPT-6-based Codex as identified by the session; exact runtime build identifier unavailable. No swarm, delegated agents, consensus vote, independent reviewer or external model run is claimed. Forecast model: offline shrinkage/Poisson/normal sensitivity baselines and explicitly elicited MMA regimes, with assumptions documented above and in code.

Local verification: [reproducible checks](research/check.py) passed all 14-event structure and arithmetic checks; source truth and predictive quality were not independently certified.

Gaps: independent calibration; full schedule-adjusted season strength; verified executable prices and book rules; final inactives/starters; many original goalie confirmations; comparable NFL pressure rates; primary-source NBA possession/usage validation; UFC current medical/weight-cut evidence. Exact ESPN MMA IDs could not be resolved from the attempted summary route; official card evidence supports names/date but not those numerical IDs or individual bout start times. Downloaded data is a cutoff snapshot, not ongoing monitoring.

Checkpoints completed: fixture/source check; input normalization and conflicts; probability/scenario calculation; local integrity/math verification. Source failures and fallbacks: ESPN web challenge screens were not bypassed, NHL API 403s were not retried, and accessible public ESPN JSON was used as a separate statistical source. UFC public pages were downloadable despite browser-reader failures; no login, paywall or geographic access control was bypassed. Search snippets are labeled where the full article was unavailable.

Reviewer checkpoints still needed: one fresh official lineup/inactive check near each start (NHL about 30 minutes before puck drop, NFL after inactive lists, NBA after final injury/rotation updates); one weigh-in/medical/card check January 23 for MMA; only then one authorized price/rule check. If the requested source is blocked, try one official club/league fallback and retain an explicit gap; do not poll indefinitely or silently substitute stale status. These are handoff checkpoints, not scheduled waits or completed future checks.

Local checks establish report structure and arithmetic only; they carry no independent authority over facts or predictive accuracy. All 14 references, estimates and scenarios are conditional, with no guarantees.

"""Offline sensitivity calculations; deliberately uncalibrated, not betting advice.

Run from any directory: python3 /path/to/research/model.py
Only Python's standard library and the adjacent input snapshot are required.
"""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
D = json.loads((ROOT / 'inputs.json').read_text())


def normal_cdf(x):
    return (1 + math.erf(x / math.sqrt(2))) / 2


def form(event, code, league):
    """Recent margin plus opponent strength, with 20 neutral pseudo-games.

    Opponent strengths are season xG differential/game (NHL) or observed
    points differential/game (NFL/NBA), not contemporaneous Elo estimates.
    This is a partial schedule adjustment, with circularity and no full SRS fit.
    """
    rows = event['recent'][code]
    teams = D[league + '_teams']
    vals = []
    for row in rows:
        o = teams[row['opponent']]
        strength = ((o['xGoalsFor'] - o['xGoalsAgainst']) / o['games_played']
                    if league == 'nhl' else o['pf'] - o['pa'])
        vals.append(row['margin'] + strength)
    return sum(vals) / (len(vals) + 20)


def hockey_probs(a, h):
    """Independent Poisson regulation goals, 50/50 winner after tied regulation.

    For totals only, add one deciding goal to tied scores. Book settlement
    must be checked independently. Infinite tail omitted here is <1e-10.
    """
    away = total_under = away_plus = home_plus = 0.0
    au2 = au3 = ho2 = 0.0
    mass = 0.0
    for i in range(40):
        pi = math.exp(-a) * a ** i / math.factorial(i)
        for j in range(40):
            p = pi * math.exp(-h) * h ** j / math.factorial(j)
            mass += p
            away += p * (1 if i > j else .5 if i == j else 0)
            total_under += p * (i + j + (i == j) < 6.5)
            away_plus += p * (i - j >= -1)
            home_plus += p * (j - i >= -1)
            # Split the deciding goal equally across teams on a regulation tie.
            au2 += p * ((i < 3) if i != j else .5*((i < 3)+(i+1 < 3)))
            au3 += p * ((i < 4) if i != j else .5*((i < 4)+(i+1 < 4)))
            ho2 += p * ((j >= 3) if i != j else .5*((j >= 3)+(j+1 >= 3)))
    assert abs(mass - 1) < 1e-9
    return {'away_win': away, 'home_win': 1-away,
            'under_6.5': total_under, 'over_6.5': 1-total_under,
            'away_plus_1.5': away_plus, 'home_plus_1.5': home_plus,
            'away_under_2.5':au2, 'home_over_2.5':ho2,
            'away_under_3.5':au3, 'away_over_2.5':1-au2}


def nhl(event):
    teams = D['nhl_teams']
    league_rate = sum(t['xGoalsFor'] for t in teams.values()) / sum(t['games_played'] for t in teams.values())
    def rate(code, side):
        t = teams[code]
        return (t['xGoals' + side] + 20 * league_rate) / (t['games_played'] + 20)
    def goalie(code):
        name = D['nhl_starters'][code][0]
        g = D['nhl_goalies'][name]
        # GSAx/60 shrunk with twenty 60-minute replacement-level games.
        return g['gsax'] / (g['minutes']/60 + 20)
    a, h = event['away_code'], event['home_code']
    shift = max(-.25, min(.25, .2 * (form(event,a,'nhl') - form(event,h,'nhl'))))
    la = max(.5, rate(a,'For') * rate(h,'Against') / league_rate - .08 - goalie(h) + shift)
    lh = max(.5, rate(h,'For') * rate(a,'Against') / league_rate + .08 - goalie(a) - shift)
    # Scenario changes are analyst stress assumptions, not measured injury values.
    changes = {3:(-.25,.10),4:(-.25,.30),5:(.30,-.20),6:(.35,-.30),
               7:(.30,-.30),8:(.30,-.30),9:(-.25,.35),10:(-.30,.30)}
    da, dh = changes[event['number']]
    return {'base_goal_means':[la,lh], 'adverse_goal_means':[la+da,lh+dh],
            'base':hockey_probs(la,lh),'adverse':hockey_probs(la+da,lh+dh),
            'adjusted_recent_form':{a:form(event,a,'nhl'),h:form(event,h,'nhl')}}


def points(event):
    league = event['league']
    teams = D[league+'_teams']
    avg = sum(t['pf']*t['games'] for t in teams.values()) / sum(t['games'] for t in teams.values())
    a,h = event['away_code'],event['home_code']
    prior = 8 if league == 'nfl' else 20
    def rate(c,k):
        t=teams[c]
        return (t[k]*t['games'] + prior*avg)/(t['games']+prior)
    home = 1.5 if league == 'nfl' else 2
    shift = .15*(form(event,a,league)-form(event,h,league))
    la=(rate(a,'pf')+rate(h,'pa'))/2-home/2+shift
    lh=(rate(h,'pf')+rate(a,'pa'))/2+home/2-shift
    # Existing absences already appear in season/recent data; these are residual
    # scenario stresses, not a second full subtraction of star-player value.
    changes={11:(-4,1),12:(-1,3),13:(-3,2),14:(-2,6)}
    if event['number']==13:
        la-=1.5  # Known SF receiver/guard absences, residual assumption.
    if event['number']==14:
        la-=1.5  # Residual current-rotation adjustment beyond season baseline.
    da,dh=changes[event['number']]
    line={11:47.5,12:44.5,13:44.5,14:228.5}[event['number']]
    sd_margin=13.5 if league=='nfl' else 12
    sd_total=14 if league=='nfl' else 17
    def probs(x,y):
        # NFL regular-season moneyline draw is separately modeled as integer
        # margin zero; do not hide a push inside the losing probability.
        tie=(normal_cdf((.5-(x-y))/sd_margin)-normal_cdf((-.5-(x-y))/sd_margin)) if league=='nfl' else 0
        win=1-normal_cdf((.5-(x-y))/sd_margin) if league=='nfl' else normal_cdf((x-y)/sd_margin)
        return {'away_win':win,'home_win':1-win-tie,'draw':tie,
                'away_plus_3.5':normal_cdf((x-y+3.5)/sd_margin),
                'under_'+str(line):normal_cdf((line-x-y)/sd_total),
                'over_'+str(line):1-normal_cdf((line-x-y)/sd_total)}
    return {'base_point_means':[la,lh], 'adverse_point_means':[la+da,lh+dh],
            'base':probs(la,lh),'adverse':probs(la+da,lh+dh),
            'adjusted_recent_form':{a:form(event,a,league),h:form(event,h,league)}}


def calculate():
    out=[]
    for e in D['events']:
        if e['league']=='mma':
            # Elicited regime/survival assumptions, not fitted fight models.
            if e['number']==1:
                base=.55*.70+.45*.35
                adverse=.35*.65+.65*.30
                p={'base':{'away_win':base,'home_win':1-base,'over_1.5':.73},
                   'adverse':{'away_win':adverse,'home_win':1-adverse,'over_1.5':.62}}
            else:
                p={'base':{'home_win':.60,'away_win':.40,'over_1.5':.66},
                   'adverse':{'home_win':.48,'away_win':.52,'over_1.5':.76}}
        else:
            p=nhl(e) if e['league']=='nhl' else points(e)
        for scenario in ['base','adverse']:
            assert all(0 <= q <= 1 for q in p[scenario].values())
        out.append({'number':e['number'],'event':e['away']+' vs '+e['home'],**p})
    return out


if __name__ == '__main__':
    print(json.dumps(calculate(),indent=2))

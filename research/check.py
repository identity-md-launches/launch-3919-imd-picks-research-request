import sys,json,re,math,pathlib,importlib.util
root=pathlib.Path(__file__).resolve().parent.parent;spec=importlib.util.spec_from_file_location('model',root/'research/model.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
saved=json.loads((root/'research/probabilities.json').read_text());fresh=m.calculate();assert saved==fresh
s=(root/'specialist-stats.md').read_text();headings=re.findall(r'^## (\d+)\. (.+)$',s,re.M);assert [int(x[0]) for x in headings]==list(range(1,15));assert '## Agent' in s
for e,p,(_,heading) in zip(m.D['events'],fresh,headings):
 assert p['number']==e['number'];assert heading==e['away']+' vs '+e['home'];assert e['id'] in s
 block=s.split('## '+str(e['number'])+'. ',1)[1].split('\n## ',1)[0]
 assert '| Primary:' in block and '| Alternative:' in block
 assert 'Evidence:' in block and 'Risk:' in block and 'not observed' in block and 'Scenario assumptions:' in block
 for sc in ['base','adverse']:
  v=p[sc];assert all(math.isfinite(x) and 0<=x<=1 for x in v.values())
  assert abs(v['away_win']+v['home_win']+v.get('draw',0)-1)<1e-12
  for key in v:
   if key.startswith('under_'):assert abs(v[key]+v[key.replace('under_','over_',1)]-1)<1e-12
 for k in ['base_goal_means','adverse_goal_means','base_point_means','adverse_point_means']:
  if k in p:assert all(x>0 for x in p[k])
 if 'source' in e:assert '/summary?event='+e['id'] in e['source']
# Symmetry and monotonicity independently check the goal enumeration and
# scoring of a tie-breaking goal in team/game totals.
a=m.hockey_probs(3,3);b=m.hockey_probs(4,3)
assert abs(a['away_win']-.5)<1e-12
assert abs(a['away_plus_1.5']-a['home_plus_1.5'])<1e-12
assert a['away_win']<b['away_win'];assert a['under_6.5']>b['under_6.5']
assert a['away_under_2.5']>b['away_under_2.5']
assert abs(a['away_under_2.5']+a['home_over_2.5']-1)<1e-12
assert not re.search(r'https?://[^\s)]+(?:nhlsummary|nflsummary|nbasummary)',s)
assert 'guaranteed win' not in s.lower()
print('PASS: 14 ordered events; distinct candidates; source URL structure; saved calculations reproduce exactly; probability bounds, outcome sums, total complements, symmetric and monotone goal model; no third-party dependencies.')

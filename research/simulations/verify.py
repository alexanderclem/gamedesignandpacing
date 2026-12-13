"""Local checks, no packages or network."""
from pathlib import Path
from urllib.parse import urlparse
import csv
import re
import tour

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    with (ROOT / path).open(newline="") as f:
        return list(csv.DictReader(f))


evidence = read('onboarding/evidence.csv')
bench = read('progression-curves/benchmarks.csv')
assert len(evidence) == 99 and len(bench) == 127
assert len({r['game'] for r in evidence}) == 10
assert {r['game'] for r in bench} == {r['game'] for r in evidence}
for r in evidence:
    t = int(r['media_second'])
    assert r['position'] == f"{t//60}:{t%60:02}"
    assert urlparse(r['url']).scheme == 'https'
for r in bench:
    assert urlparse(r['source']).scheme == 'https'
    assert int(r['value']) >= 0
ideas = read('game-concepts/candidates.csv')
assert len({r['working_title'] for r in ideas}) == 36
for r in ideas:
    ratings = [int(x) for x in list(r.values())[3:12]]
    assert min(ratings) >= 1 and max(ratings) <= 5
    assert sum(ratings) == int(r['sum_45'])
    assert sum(x*w for x,w in zip(ratings,[1,2,1,3,1,1,1,2,2])) == int(r['weighted_70'])
for md in ROOT.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',md.read_text()):
        if not link.startswith('https://'):
            assert (md.parent / link.split('#')[0]).exists(), (md, link)
    assert not re.search(r'@[a-z0-9_.]+@',md.read_text())

assert sum(tour.WEIGHTS) == 100
assert tour.quant([10,None,5]) == 10
assert tour.quant([10,None,5],.9) == 'NR'
trace = []
run = tour.simulate(42,trace=trace)
assert run['first'] == 192 and run['finish'] == 3084
assert trace == [[int(x) if i!=2 else x for i,x in enumerate(r.values())] for r in read('simulations/trace.csv')]
for case in tour.SCENARIOS.values():
    for seed in range(12):
        r = tour.simulate(seed,**case)
        assert all(a<=b and c<=d for (a,c),(b,d) in zip(r['days'],r['days'][1:]))
        if r['finish'] is not None:
            assert r['first'] <= r['final'] <= r['finish'] <= sum(tour.BUDGETS)
            assert r['days'][-1] == (8,64)
series = read('simulations/first-30.csv')
assert len(series) == 1801
owned = 0
for i,row in enumerate(series):
    assert int(row['elapsed_second']) == i
    assert sum(int(row[k]) for k in ['new','redeem','repeat','miss','delivery']) == (500 if i and i%12 == 0 else 0)
    owned += int(row['new']) + int(row['redeem'])
    assert float(row['mean_owned']) == owned/500
sessions = read('simulations/sessions.csv')
assert len(sessions) == 92
for row in sessions:
    assert 0 <= float(row['completed_pct']) <= float(row['entered_final_pct']) <= 100
assert sessions[0]['median_owned'] == sessions[-1]['median_owned'] == '41'
assert sessions[6]['book_p50_s'] == '3072'
print("Passed: evidence, curves, concept ratings, links, ledgers, milestones and time series.")

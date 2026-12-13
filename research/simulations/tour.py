"""Original ferry collection experiment. Python 3.10+, standard library only."""
from pathlib import Path
from collections import Counter
import csv
import math
import random

OUT = Path(__file__).resolve().parent
RUNS = 500
DAYS = 7
# First session 30 minutes. Six more, 12 minutes each.
BUDGETS = [1800] + [720] * (DAYS - 1)
PRIZES = [1, 2, 3, 4, 6, 8, 11, 16]
WEIGHTS = [36, 25, 16, 10, 6, 4, 2, 1]
FARES = [1800, 3200, 5200, 7800, 11500, 16000, 22000]
N = len(FARES) + 1
SCENARIOS = {
    "baseline": {},
    "no_credit": {"threshold": 0},
    "credit_4": {"threshold": 4},
    "credit_16": {"threshold": 16},
    "slow_action": {"cycle": 18},
    "beginner": {"success": 0.55},
    "expert": {"success": 0.98},
    "no_away": {"away": 0},
    "uncapped_away": {"away": 100000},
    "double_fare": {"price": 2},
    "early_lucky": {"lucky": True},
    "no_parallel": {"parallel": False},
    "no_recovery": {"salvage": False},
    "first_session_only": {"days": 1},
}


def simulate(seed, *, threshold=8, cycle=12, success=.8, away=.25, price=1,
             lucky=False, parallel=True, salvage=True, days=DAYS, trace=None):
    # Independent streams so a changed route does not consume skill outcomes.
    skill, loot = random.Random(seed), random.Random(seed + 1000003)
    sets = [set() for _ in range(N)]
    credit = [0] * N
    frontier = balance = rate = spent = generated = elapsed = misses = attempts = 0
    earned_away = 0
    last_new = longest = 0
    first_gate = end_gate = finish = None
    checkpoints = []

    def fare():
        return FARES[frontier] * 3**frontier * price if frontier < N - 1 else 0

    def event(kind):
        if trace is not None:
            trace.append([elapsed, day, kind, frontier + 1, sum(map(len, sets)),
                          int(balance), rate, spent, int(earned_away)])

    def travel():
        nonlocal balance, spent, frontier, first_gate, end_gate
        if fare() and balance >= fare() and len(sets[frontier]) >= 5:
            ticket = fare()
            balance -= ticket
            spent += ticket
            frontier += 1
            if frontier == 1:
                first_gate = elapsed
            if frontier == N - 1:
                end_gate = elapsed
            event("travel")

    for day, budget in enumerate(BUDGETS[:days], 1):
        if finish is None:
            if day > 1:
                grant = min(math.floor(fare() * away), math.floor(86400 * .05 * rate))
                earned_away += grant
                generated += grant
                balance += grant
                event("return")
                travel()
            for _ in range(budget // cycle):
                elapsed += cycle
                attempts += 1
                if parallel:
                    balance += rate * cycle
                    generated += rate * cycle
                z = frontier
                if z == N - 1:
                    z = next(j for j in reversed(range(N)) if len(sets[j]) < 8)
                if len(sets[z]) == 8:
                    # Once local book is full, each paid delivery yields 4% of fare.
                    bonus = fare() // 25
                    kind = "delivery"
                else:
                    won = skill.random() < success or attempts == 1
                    bonus = 0
                    if won:
                        rank = loot.choices(range(8), weights=WEIGHTS)[0]
                        if attempts == 1:
                            rank = 7 if lucky else 0
                        kind = "new"
                        if rank in sets[z]:
                            credit[z] += 1
                            kind = "repeat"
                            if threshold and credit[z] >= threshold:
                                credit[z] -= threshold
                                rank = max(set(range(8)) - sets[z])
                                kind = "redeem"
                        if rank not in sets[z]:
                            sets[z].add(rank)
                            values = [PRIZES[r] * 3**i for i, group in enumerate(sets) for r in group]
                            rate = sum(sorted(values)[-4:])
                            longest = max(longest, elapsed - last_new)
                            last_new = elapsed
                    else:
                        misses += 1
                        kind = "miss"
                        bonus = 6 * 3**z if salvage else 0
                # Nonparallel policy forces a separate paid collection interval.
                if not parallel:
                    if elapsed + cycle <= sum(BUDGETS[:day]):
                        elapsed += cycle
                        balance += rate * cycle
                        generated += rate * cycle
                balance += bonus
                generated += bonus
                event(kind)
                travel()
                assert balance >= 0 and balance + spent == generated
                if sum(map(len, sets)) == N * 8:
                    finish = elapsed
                    break
                if elapsed >= sum(BUDGETS[:day]):
                    break
            if finish is None:
                elapsed = sum(BUDGETS[:day])
        checkpoints.append((frontier + 1, sum(map(len, sets))))
    assert rate == sum(sorted(PRIZES[r] * 3**i for i, group in enumerate(sets) for r in group)[-4:])
    assert all(len(sets[i]) >= 5 for i in range(frontier))
    assert not threshold or all(v < threshold for v in credit)
    return dict(first=first_gate, final=end_gate, finish=finish, days=checkpoints,
                away=earned_away, misses=misses, attempts=attempts,
                drought=max(longest, elapsed - last_new))


def quant(values, q=.5):
    # Unreached endpoints remain above all timed achievements.
    ordered = sorted(math.inf if x is None else x for x in values)
    result = ordered[math.ceil(len(ordered) * q) - 1]
    return "NR" if math.isinf(result) else result


def save(name, rows):
    with (OUT / name).open("w", newline="") as output:
        csv.writer(output, lineterminator="\n").writerows(rows)


def main():
    summary = [["scenario", "session", "starters", "median_area", "median_owned",
                "entered_final_pct", "completed_pct", "first_gate_p50_s", "final_gate_p50_s",
                "book_p50_s", "book_p90_s", "max_discovery_gap_p50_s"]]
    seconds = [Counter() for _ in range(1801)]
    for label, options in SCENARIOS.items():
        results = []
        for seed in range(RUNS):
            sample = [] if label == "baseline" else None
            results.append(simulate(seed, trace=sample, **options))
            if sample is not None:
                for t, d, action, *_ in sample:
                    if d == 1:
                        seconds[t][action] += 1
        for j in range(len(results[0]["days"])):
            pts = [r["days"][j] for r in results]
            cap = sum(BUDGETS[:j+1])
            def by(key, p=.5):
                return quant([r[key] if r[key] is not None and r[key] <= cap else None for r in results], p)
            summary.append([label, j+1, RUNS, quant([a for a,b in pts]), quant([b for a,b in pts]),
                            round(100*sum(a==N for a,b in pts)/RUNS,1),
                            round(100*sum(b==N*8 for a,b in pts)/RUNS,1),
                            by("first"), by("final"), by("finish"), by("finish",.9),
                            quant([r["drought"] for r in results]) if j==len(results[0]["days"])-1 else ""])
    save("sessions.csv", summary)
    kinds = ["new", "redeem", "repeat", "miss", "delivery", "travel"]
    rows = [["elapsed_second", "mean_area", "mean_owned"] + kinds]
    area, owned = RUNS, 0
    for t, counts in enumerate(seconds):
        area += counts["travel"]
        owned += counts["new"] + counts["redeem"]
        rows.append([t, area/RUNS, owned/RUNS] + [counts[k] for k in kinds])
    save("first-30.csv", rows)
    trace = []
    simulate(42, trace=trace)
    save("trace.csv", [["active_second","session","event","furthest_stop","owned","wallet",
                        "per_second","spent","away_total"]] + trace)


if __name__ == "__main__":
    main()

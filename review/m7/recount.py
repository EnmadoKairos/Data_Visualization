"""Independent snapshot checks for the reading of D2–D4. No project imports."""
import csv
from collections import Counter
from datetime import datetime, date
from math import acos, cos, pi, sqrt
from pathlib import Path
from statistics import median

import openpyxl

raw = Path(__file__).resolve().parents[2] / 'data/raw'
with next(raw.glob('celestrak/*.csv')).open(encoding='utf-8-sig') as file:
    rows = list(csv.DictReader(file))
sat = {int(r['NORAD_CAT_ID']): r for r in rows}
assert len(rows) == len(sat) == 70882
assert all(r['LAUNCH_DATE'] <= '2026-10-05' and bool(r['DECAY_DATE']) ==
           (r['OPS_STATUS_CODE'] == 'D') for r in rows)
live = [r for r in rows if not r['DECAY_DATE']]
earth = [r for r in live if (r['ORBIT_CENTER'], r['ORBIT_TYPE']) == ('EA', 'ORB')]
valid = [r for r in earth if r['APOGEE'] and r['PERIGEE']]
keep = [r for r in valid if not r['DATA_STATUS_CODE']]
assert [len(x) for x in (live, earth, valid, keep)] == [35225, 34907, 34575, 34101]
assert sum(r['OWNER'] == 'US' for r in earth) - sum(r['OWNER'] == 'US' for r in keep) == 763
assert sum(not r['RCS'] for r in rows) == 37951
assert max(r['LAUNCH_DATE'] for r in rows if r['RCS']) == '2017-04-18'
assert sum(r['LAUNCH_DATE'] >= '2020' for r in earth) == 17431


def heights(r):
    p, a = float(r['PERIGEE']), float(r['APOGEE'])
    assert 0 < p <= a
    return p, (p+a)/2, a


def periods(triples):
    errors = []
    for p, a, t in triples:
        try:
            p, a, t = map(float, (p, a, t))
        except (ValueError, TypeError):
            continue
        if 0 < p <= a and t > 0:
            minutes = pi/30 * sqrt((6378 + (p+a)/2)**3 / 398600)
            errors.append(abs(t-minutes) > 0.05*minutes)
    return len(errors), sum(errors)


assert periods((r['PERIGEE'], r['APOGEE'], r['PERIOD']) for r in valid) == (34575, 0)
low = [r for r in keep if heights(r)[2] < 2000]
cross = [r for r in keep if heights(r)[0] < 2000 <= heights(r)[2]]
assert sum(heights(r)[2] == 2000 for r in keep) == 2
assert sum(heights(r)[1] < 2000 for r in keep) == 28699
assert Counter(r['OBJECT_TYPE'] for r in low) == {'PAY':17470, 'DEB':9825, 'R/B':992, 'UNK':53}
assert Counter(r['OBJECT_TYPE'] for r in cross) == {'PAY':150, 'DEB':1736, 'R/B':597}
pay = [r for r in low if r['OBJECT_TYPE'] == 'PAY']
deb = [r for r in low if r['OBJECT_TYPE'] == 'DEB']
rb = [r for r in cross if r['OBJECT_TYPE'] == 'R/B']


def count(group, left, right):
    h = list(map(heights, group))
    return (len(h), sum(left <= p and a < right for p,m,a in h),
            sum(left <= m < right for p,m,a in h), sum(p < right and a >= left for p,m,a in h))


for group, left, right, expected, span, long_paths, split, peak, bins in [
        (pay,400,500,(17470,10336,10511,10746),2,316,1364,(4,10511),19),
        (deb,700,900,(9825,2662,4669,6688),98,4870,7248,(8,2517),17)]:
    assert count(group, left, right) == expected
    h = list(map(heights, group))
    assert median(a-p for p,m,a in h) == span
    assert sum(a-p >= 100 for p,m,a in h) == long_paths
    assert sum(p//100 != a//100 for p,m,a in h) == split
    freq = Counter(m//100 for p,m,a in h)
    assert freq.most_common(1)[0] == peak and len(freq) == bins
    print('Band', left, right, expected, 'peak', peak, 'median span', span)

other = [r for r in pay if not r['OBJECT_NAME'].startswith('STARLINK-')]
assert count(other,400,500)[::2] == (6322,875)
assert Counter(r['OWNER'] for r in other)['US'] == 1587
for g, hh in [(pay,.545), (other,.165)]:
    assert round(sum((n/len(g))**2 for n in Counter(r['OWNER'] for r in g).values()),3) == hh
groups = [key for key,n in Counter(r['OBJECT_ID'][:8] for r in deb).most_common(5)]
assert groups[0] == '1999-025'
for n, expected in [(1,(7519,3089)), (5,(5318,1832))]:
    assert count([r for r in deb if r['OBJECT_ID'][:8] not in groups[:n]],700,900)[::2] == expected
unknown = [r for r in pay if not r['OPS_STATUS_CODE']]
assert len(unknown) == 1104 and all(r['LAUNCH_DATE'] < '2010' for r in unknown)
assert sum(r['LAUNCH_DATE'] < '2010' for r in pay) == 1652
assert [count(g,1400,1500)[2] for g in (unknown,pay)] == [432,561]
assert Counter(r['OPS_STATUS_CODE'] for r in pay) == {'+':15440,'P':382,'B':2,'X':9,'-':533,'':1104}


def below(r, h):
    # Numerically integrate the area swept in true anomaly, independent of
    # the eccentric-anomaly expression used to generate the published results.
    p, m, a = heights(r)
    if h <= p:
        return 0
    if h >= a:
        return 1
    e = (a-m)/(6378+m)
    v = acos(((6378+m)*(1-e*e)/(6378+h)-1)/e)
    steps = 256
    angles = ((i+.5)*v/steps for i in range(steps))
    return v/pi*(1-e*e)**1.5 * sum((1+e*cos(x))**-2 for x in angles)/steps


assert sum(heights(r)[1] < 2000 for r in rb) == 31
assert [median(x) for x in list(zip(*map(heights, rb)))[::2]] == [353,29977]
times = [below(r,2000) for r in rb]
assert round(100*median(times),2) == 5.18 and sum(t < .1 for t in times) == 473
assert [round(sum(below(r,h) for r in cross),1) for h in (1999,2000,2001)] == [449.1,449.9,450.4]
mean = sum(below(r,900)-below(r,700) for r in deb)/len(deb)
assert round(100*mean,1) == 46.6
print('Integrated mean debris band fraction', mean, 'median rocket stage fraction', median(times))

assert Counter(r['LAUNCH_DATE'] for r in rows if r['OBJECT_NAME'].startswith('FENGYUN 1C DEB')
               and r['OBJECT_TYPE']=='DEB') == {'1999-05-10':3531}
for start, expected in [(2016,(2664,482,1849,1711)), (2021,(14317,1090,12905,4527))]:
    cohort = [r for r in rows if start <= int(r['LAUNCH_DATE'][:4]) < start+5 and r['OBJECT_TYPE']=='PAY']
    freq = Counter(r['OBJECT_ID'][:8] for r in cohort)
    assert (len(cohort), len(freq), sum(n for n in freq.values() if n >= 10),
            sum(not r['OBJECT_NAME'].startswith('STARLINK-') for r in cohort)) == expected

book = openpyxl.load_workbook(next(raw.glob('ucs/*.xlsx')), read_only=True, data_only=True)
ucs = [r for r in book['Sheet1'].iter_rows(min_row=2,values_only=True) if any(r)]
book.close()
assert periods((r[11],r[12],r[15]) for r in ucs) == (7500,621)
leo = [r for r in ucs if r[8].upper() == 'LEO']
assert (len(leo),sum(r[29]=='Estimated' for r in leo),sum(r[11] is None for r in leo),
        sum(float(r[12] or 0)>35000 for r in leo)) == (6768,3363,7,2)
distinct = list(dict.fromkeys(ucs))
numbers = Counter(int(r[26]) for r in distinct)
ids = Counter(r[25].strip().upper() for r in distinct)
assert (len(ucs),len(distinct),len(numbers)) == (7560,7553,7551)
assert numbers.keys() <= sat.keys()
assert sum(sat[int(r[26])]['OBJECT_TYPE'] != 'PAY' for r in distinct) == 55
assert sum(sat[int(r[26])]['OBJECT_ID'] != r[25].strip().upper() for r in distinct) == 118
outcomes = Counter()
for r in distinct:
    k, des = int(r[26]), r[25].strip().upper()
    s = sat[k]
    if numbers[k]>1:
        reason = 'key'
    elif ids[des]>1:
        reason = 'piece'
    elif des != s['OBJECT_ID']:
        reason = 'disagree'
    elif s['OBJECT_TYPE']!='PAY':
        reason = 'type'
    elif s['LAUNCH_DATE']>'2023-05-01' or (s['DECAY_DATE'] and s['DECAY_DATE']<='2023-05-01'):
        reason = 'window'
    elif not isinstance(r[19],datetime):
        reason = 'date'
    else:
        gap = abs((r[19].date()-date.fromisoformat(s['LAUNCH_DATE'])).days)
        reason = 'gap' if gap > 1 else 'one' if gap else 'exact'
    outcomes[reason] += 1
print('After exact duplicates', outcomes)
assert outcomes == dict(key=4,piece=3,disagree=115,type=42,window=146,date=3,gap=63,exact=6670,one=507)
eligible = [r for r in distinct if numbers[int(r[26])]==ids[r[25].strip().upper()]==1 and r[8].upper()=='LEO']
assert len(eligible)==6754 and sum((r[3].strip(),r[4].strip())==('USA','SpaceX') for r in eligible)==3938
print('Raw checks passed')

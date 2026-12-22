"""Check report values against the frozen tables, independently of chart rendering."""
import json
import re
from pypdf import PdfReader
from figures import HERE, DATA, read

doc = PdfReader(HERE / 'D2.pdf')
assert len(doc.pages) == 9
pages = [(p.extract_text()+"\n"+p.extract_text(extraction_mode="layout")).replace(",", "") for p in doc.pages]
checks = 0


def contains(page, *values):
    global checks
    for v in values:
        assert re.search(r"(?<!\d)" + re.escape(str(v)) + r"(?!\d)", pages[page-1]), (page, v)
        checks += 1


def one(table, **filters):
    row, = read(table, **filters)
    return row


s = json.loads((DATA / "reconciliation.json").read_text())
q = json.loads((DATA / "quality.json").read_text())
web = (HERE.parent / "03-visualization/index.html").read_text(encoding="utf-8")
d = json.loads(web.split('id="evidence">')[1].split('</script>')[0])
for kind, part in d['boundary'].items():
    contains(1, part['contained'], f"{part['contained']/s['leo']:.1%}")
    assert part['contained'] == sum(int(r['objects']) for r in read('composition', object_type=kind))
contains(1, s['leo'], s['ucs_rows'], s['satcat_records'])
contains(2, s['candidates'], s['classifiable'], *s['regions'].values(),
         q['candidate']['flagged_elements'], one('fields', source='satcat', field='RCS')['blank'])
for r in read('coverage', dimension='launch_decade'):
    contains(2, r['rows'])
    for n in (int(r['missing_rcs']), int(r['rows'])-int(r['clear_geometry'])):
        contains(2, f"{n/int(r['rows']):.1%}")
for r in read('m3/status', dimension='launch_decade'):
    contains(2, r['n'])
    contains(2, f"{int(r['unknown'])/int(r['n']):.1%}")
contains(3, *s['ucs_rows_by_reason'].values(), *s['satcat_by_ucs_link'].values(),
         s['ucs_consistent_exact_day'], s['ucs_consistent_no_date_gap_limit'], s['leo_active_no_ucs_key'],
         q['ucs_all']['period_checked'], q['ucs_all']['period_error_gt_5pct'], q['candidate']['period_checked'],
         q['independent_checks_after_exact_repeats']['designator_disagree'])
for k in ('payload', 'debris'):
    p = one('m3/contrasts', kind=k, rule='primary')
    for key in ('whole', 'midpoint', 'touches'):
        contains(4 if k == 'payload' else 1, p[key])
    assert sum(d[k]['mid']) == int(p['population'])
    peak = one('m3/peaks', kind=k, width='100', offset='0')
    spans = one('m3/spans', kind=k)
    contains(4, peak['count'], spans['median'], spans['ge100'], spans['spanning_bins'],
             f"{int(peak['count'])/int(peak['n']):.1%}", f"{int(spans['ge100'])/int(spans['n']):.1%}")
    r = one('m3/contrasts', kind=k, rule='inclination95_100')
    best = max(read('m3/joint', kind=k), key=lambda x: int(x['objects']))
    contains(5, r['population'], r['midpoint'], best['objects'], best['measured'])
    for rule in ['primary', 'allow_flagged', 'perigee_rule'] + (
            ['no_starlink', 'no_us'] if k == 'payload' else ['without_1999-025', 'without_top5']):
        r = one('m3/contrasts', kind=k, rule=rule)
        contains(6, f"{int(r['midpoint'])/int(r['population']):.1%}")
    assert sum(d[k]['kept']) == int(one('m3/contrasts', kind=k,
        rule='no_starlink' if k == 'payload' else 'without_1999-025')['population'])
for rule in ('primary', 'no_starlink', 'allow_flagged'):
    r = one('m3/concentration', source='SATCAT', rule=rule)
    contains(6, f"{int(r['top1'])/int(r['n']):.1%}")
    if rule != 'allow_flagged':
        contains(6, f"{float(r['hhi']):.3f}")
for r in read('m3/exclusions', population='all'):
    contains(6, r['excluded'], r['candidates'], f"{int(r['excluded'])/int(r['candidates']):.2%}")
for r in read('composition', object_type='payload'):
    contains(6, r['objects'])
for rule in ('contained', 'midpoint', 'perigee'):
    r = one('sensitivity', rule=rule)
    contains(7, *(r[c] for c in ('selected', 'debris', 'payload', 'rocket_body')))
b = read('m3/boundary')
rb = one('m3/boundary', kind='rocket_body')
contains(7, rb['median_perigee'], rb['median_apogee'], rb['midpoint_lt_2000'],
         f"{float(rb['median_fraction']):.2%}", sum(d['fractions'][:2]))
for key in ('below1999', 'below2001', 'time_sum', 'time_sum_le40000'):
    contains(7, f"{sum(float(r[key]) for r in b):.1f}")
contains(8, *d['years'], q['catalog_launch_dates_fengyun_prefix']['1999-05-10'])
for r in read('m3/history')[:2]:
    contains(8, r['payloads'], r['designator_groups'], r['without_starlink'],
             f"{int(r['payloads_in_ge10'])/int(r['payloads']):.1%}")
r = one('m3/contrasts', kind='debris', rule='primary')
contains(9, int(r['touches'])-int(r['midpoint']),
         *(f"{float(r[k])/int(r['population']):.1%}" for k in ('time_sum', 'midpoint', 'touches')))
print(f"D2 passed {checks} page-level numeric checks")

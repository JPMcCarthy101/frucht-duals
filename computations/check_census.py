"""Reconcile the published working table with the archived complete GAP export."""
import ast
import csv
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
def rows(path):
    with (ROOT / path).open(newline='') as stream:
        return list(csv.DictReader(stream))

def key(row):
    return int(row['order']), int(row['perfgrp_index'])

if __name__ == '__main__':
    complete = rows('data/catalogue/perfect_census.csv')
    raw = rows('data/catalogue/census_raw.csv')
    index = {key(entry):entry for entry in complete}
    assert len(index) == len(raw) == len(complete) == 55
    assert {key(entry) for entry in raw} == set(index)
    assert sum(n < 3420 for n, k in index) == 30
    assert len({n for n, k in index if n < 3420}) == 20
    assert [k for n, k in index if n == 3420] == [1]
    positive = set()
    for entry in raw:
        n, k = key(entry)
        row = index[n,k]
        assert entry['is_perfect'] == 'true'
        assert (entry['catalogue_name'],entry['is_CCT'],entry['centre_order']) == (
            row['catalogue_structure'],row['is_CCT'],row['centre_order'])
        quotients = set(ast.literal_eval(entry['simple_quotients']))
        assert quotients == set(map(int,re.findall(r'\d+',row['simple_quotient_orders'])))
        for location in row['source_files'].split(' | '):
            assert (ROOT/location).is_file(), location
        basis = row['basis']
        if row['Frucht_dual'] == 'YES':
            positive.add((n,k))
        else:
            assert row['Frucht_dual'] == 'NO'
            if basis == 'CCT':
                assert row['is_CCT'] == 'true'
            elif basis.startswith('CCT quotient'):
                assert 60 in quotients
            elif basis.startswith('Local characters'):
                order = int(basis.split()[-1])
                assert order in quotients and order in {168,360,660,1092,2448,6048}
            else:
                assert basis.startswith('A7 quotient') and 2520 in quotients and n % 7560 != 0
    assert positive == {(3420,1),(5616,1),(6072,1),(7560,1)}
    log = (ROOT / 'verification/archive/census_minimum.log').read_text()
    logged = {(int(n),int(k)) for n,k in re.findall(r'^(\d+),(\d+),',log,re.M)}
    assert logged == {pair for pair in index if pair[0] <= 3420}
    print('55 distinct perfect catalogue entries, 30 below 3420 at 20 orders.')
    print('51 exclusions; positive entries:', sorted(positive))
    print('All rows, source paths and quotient-based exclusions agree with the archived catalogue export.')


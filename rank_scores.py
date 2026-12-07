#!/usr/bin/env python3
"""Rank precomputed aggregate scores; does not process or design sequences."""
import argparse
import csv
from decimal import Decimal, DecimalException
from statistics import median
import sys

FIELDS = ['lambda', 'Fx', 'S', 'A']


def rank(source):
    reader = csv.reader(source, strict=True)
    if next(reader, None) != FIELDS:
        raise ValueError('expected CSV header: lambda,Fx,S,A')
    rows = []
    seen = set()
    for row in reader:
        if len(row) != 4:
            raise ValueError(f'line {reader.line_num}: expected four fields')
        values = tuple(Decimal(field.strip()) for field in row)
        if any(not v.is_finite() or v < 0 for v in values):
            raise ValueError(f'line {reader.line_num}: expected finite, nonnegative values')
        if values[0] in seen:
            raise ValueError(f'line {reader.line_num}: duplicate lambda')
        seen.add(values[0])
        rows.append(values)
    if len(rows) < 2:
        raise ValueError('at least two candidate lambda values are required')
    fx, s, a = (median(column) for column in list(zip(*rows))[1:])
    if not all((fx, s, a)):
        raise ValueError('zero median in Fx, S or A; normalization is undefined')
    scored = [(*row, row[1] / fx + row[2] / s - row[3] / a) for row in rows]
    return sorted(scored, key=lambda row: (-row[-1], row[0]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    try:
        rows = rank(sys.stdin)
    except (ValueError, DecimalException, csv.Error) as error:
        parser.exit(2, f'Error: {error}\n')
    writer = csv.writer(sys.stdout)
    writer.writerow([*FIELDS, 'score'])
    writer.writerows(rows)


if __name__ == '__main__':
    main()

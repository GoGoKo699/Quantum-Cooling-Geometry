#!/usr/bin/env python3
"""Exact finite checks for the grid circuit and distance law. Standard library."""
from fractions import Fraction
from itertools import combinations, permutations, product
from random import Random


def points(shape):
    return list(product(*(range(side) for side in shape)))


def distance(a, b):
    return sum(abs(i - j) for i, j in zip(a, b))


def boxes(box, contacts):
    """Split a longest axis only while both children have access to reset."""
    axis = max(range(len(box)), key=lambda i: len(box[i]))
    edge = box[axis]
    if len(edge) > 1:
        mid = len(edge) // 2
        left = {v for v in contacts if v[axis] in edge[:mid]}
        right = contacts - left
        if left and right:
            for interval, selected in [(edge[:mid], left), (edge[mid:], right)]:
                child = box.copy()
                child[axis] = interval
                yield from boxes(child, selected)
            return
    yield box


def check_layouts():
    layouts = 0
    for shape in [(3, 4), (1, 10), (2, 2, 3), (1, 2, 4), (3, 3)]:
        grid = points(shape)
        lengths = {v: {w: distance(v, w) for w in grid} for v in grid}
        for mask in range(1, 1 << len(grid)):
            contacts = {v for i, v in enumerate(grid) if mask >> i & 1}
            covered = set()
            for box in boxes(list(map(range, shape)), contacts):
                sites = set(product(*box))
                assert sites & contacts and sites.isdisjoint(covered)
                covered.update(sites)
                if len(sites) > 1:
                    # Every contact, including those outside this terminal box.
                    cost = sum(min(lengths[v][w] for w in contacts) for v in sites)
                    assert len(sites) * max(map(len, box)) <= 36 * 2**len(shape) * cost
            assert covered == set(grid)
            layouts += 1
    return layouts


def parallel(plans):
    """Merge layers on disjoint sets of sites, padding with idles."""
    depth = max(map(len, plans))
    return [sum((p[i] for p in plans if i < len(p)), []) for i in range(depth)]


def route(shape, destinations):
    """Return layers of matched edges for a source-to-destination permutation."""
    count = shape[0]
    if len(shape) == 1:
        labels = [destinations[(i,)][0] for i in range(count)]
        layers = []
        for step in range(count):
            layer = []
            for i in range(step % 2, count - 1, 2):
                if labels[i] > labels[i+1]:
                    labels[i], labels[i+1] = labels[i+1], labels[i]
                    layer.append(((i,), (i+1,)))
            layers.append(layer)
        return layers

    # Bipartite graph with an edge per token. Repeated augmenting paths
    # select the tokens using each transverse line.
    pending = [sorted(v for v in destinations if v[0] == i) for i in range(count)]
    before, after = [{} for _ in range(count)], [{} for _ in range(count)]
    transverse = []
    for slot in points(shape[1:]):
        matched = {}

        def augment(i, visited):
            for v in pending[i]:
                target = destinations[v][0]
                if target in visited:
                    continue
                visited.add(target)
                if target not in matched or augment(matched[target][0], visited):
                    matched[target] = v
                    return True
            return False

        for face in range(count):
            assert augment(face, set())
        mapping = {}
        for j, v in matched.items():
            i = v[0]
            pending[i].remove(v)
            before[i][v[1:]] = slot
            mapping[(i,)] = (j,)
            after[j][slot] = destinations[v][1:]
        line = route((count,), mapping)
        transverse.append([[(a + slot, b + slot) for a, b in layer] for layer in line])

    def faces(mappings):
        plans = []
        for i, mapping in enumerate(mappings):
            plan = route(shape[1:], mapping)
            plans.append([[((i,) + a, (i,) + b) for a, b in layer] for layer in plan])
        return parallel(plans)

    return faces(before) + parallel(transverse) + faces(after)


def check_routes():
    rng = Random(179)
    count = 0
    for shape in [(2, 3), (1, 3, 2), (3, 4), (2, 3, 4), (4, 1, 3, 2)]:
        sites = points(shape)
        targets = (permutations(sites) if len(sites) <= 6 else
                   (rng.sample(sites, len(sites)) for _ in range(100)))
        for target in targets:
            plan = route(shape, dict(zip(sites, target)))
            assert len(plan) <= (2**len(shape) - 1) * max(shape)
            labels = {v: v for v in sites}
            for layer in plan:
                touched = set()
                for a, b in layer:
                    assert distance(a, b) == 1
                    assert a not in touched and b not in touched
                    touched.update((a, b))
                    labels[a], labels[b] = labels[b], labels[a]
            assert [labels[v] for v in target] == sites
            count += 1
    return count


def check_lists():
    """Check the logical list recursion and the inverse leaf writes."""
    tested = 0
    for size, limit in [(1, 2), (7, 3), (12, 8), (10, 18)]:
        width = 1 << (size - 1).bit_length()
        for weight in range(min(size, limit) + 1):
            for locations in combinations(range(size), weight):
                lane = [int(i in locations) for i in range(width)]
                nodes = [[0] if bit else [] for bit in lane]
                stride = 1
                while len(nodes) > 1:
                    nodes = [(a + [stride + x for x in b])[:limit]
                             for a, b in zip(nodes[::2], nodes[1::2])]
                    stride *= 2
                assert nodes == [list(locations)]
                for address in nodes[0]:
                    flags = [1]
                    for k in reversed(range(width.bit_length() - 1)):
                        bit = address >> k & 1
                        flags = [active * int(bit == child)
                                 for active in flags for child in (0, 1)]
                    lane = [a ^ b for a, b in zip(lane, flags)]
                assert not any(lane)
                tested += 1
    return tested


def check_cycles():
    """Check the actual row snake and every last departure around it."""
    cases = 0
    for rows in range(2, 14, 2):
        for cols in range(2, 14):
            cycle = [(i, j) for i in range(rows)
                     for j in (range(1, cols) if i % 2 == 0 else range(cols-1, 0, -1))]
            cycle.extend((i, 0) for i in reversed(range(rows)))
            assert set(cycle) == set(points((rows, cols)))
            assert all(distance(cycle[i-1], v) == 1 for i, v in enumerate(cycle))
            n = rows * cols
            ages = [None] * n
            for t in range(n):
                for i in range(t % 2, n, 2):
                    j = (i+1) % n
                    ages[i], ages[j] = ages[j], ages[i]
                ages = [a+1 if a is not None else None for a in ages]
                ages[-1] = 0
            assert None not in ages and sorted(ages) == list(range(n))
            cases += 1
    return cases


def check_drain():
    """Propagate all 64 diagonal probabilities, including idle-site noise."""
    p = Fraction(1, 5)
    route_layers = [(2, 3), (1, 2), (3, 4), (2, 3)]
    drain_layers = [(1, 2), None, (1, 2), None]
    ages = [8, 0, 2, 8, 8, 8]
    expected = [Fraction(1)]
    for age in ages:
        q = (1 - (1-p)**age) / 2
        expected = [a*(1-q) for a in expected] + [a*q for a in expected]

    for code in range(4):
        state = [Fraction(x == (code << 3)) for x in range(64)]
        for step, edge in enumerate(route_layers + drain_layers):
            if edge:
                i, j = edge
                state = [state[x ^ ((((x >> i) ^ (x >> j)) & 1) * ((1 << i) | (1 << j)))]
                         for x in range(64)]
            for k in range(6):
                state = [(1-p)*a + p*(a + state[x ^ (1 << k)])/2
                         for x, a in enumerate(state)]
            if step >= len(route_layers):
                state = [a + state[x | 2] if not x & 2 else Fraction(0)
                         for x, a in enumerate(state)]
        assert state == expected
    return len(expected) * 4


if __name__ == "__main__":
    for label, test in [("layouts", check_layouts), ("permutations", check_routes),
                        ("sparse lists", check_lists), ("cycles", check_cycles),
                        ("exact drain probabilities", check_drain)]:
        print(f"{label}: {test()} passed")

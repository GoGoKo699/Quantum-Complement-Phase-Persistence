#!/usr/bin/env python3
"""Finite checks for complement sampling after measuring the prefix.

Run with Python 3.10 or later. No third-party packages are required.
"""

from cmath import exp as complex_exp
from itertools import product
from math import exp, factorial, isclose, pi, prod, sqrt
from random import Random


def occupations(total, width):
    """Generate nonnegative occupation vectors with the specified total."""
    if width == 1:
        yield (total,)
        return
    for count in range(total + 1):
        for tail in occupations(total - count, width - 1):
            yield (count, *tail)


def normalize(amplitudes):
    norm = sqrt(sum(abs(amplitude) ** 2 for amplitude in amplitudes))
    return tuple(amplitude / norm for amplitude in amplitudes)


def prefix_counts(occupation, suffix_dimension):
    return tuple(
        sum(occupation[start : start + suffix_dimension])
        for start in range(0, len(occupation), suffix_dimension)
    )


def ordered_prefix_amplitudes(amplitudes, batch_size, suffix_dimension):
    """Build projected local-occupation amplitudes from ordered words."""
    accumulated = {}
    labels = range(len(amplitudes))
    for word in product(labels, repeat=batch_size):
        occupation = tuple(word.count(label) for label in labels)
        record = tuple(label // suffix_dimension for label in word)
        coefficient = prod(amplitudes[label] for label in word)
        by_occupation = accumulated.setdefault(record, {})
        total, count = by_occupation.get(occupation, (0j, 0))
        by_occupation[occupation] = (total + coefficient, count + 1)

    by_counts = {}
    for record, by_occupation in accumulated.items():
        counts = tuple(record.count(u) for u in range(len(amplitudes) // suffix_dimension))
        coefficients = {
            occupation: total / sqrt(count)
            for occupation, (total, count) in by_occupation.items()
        }
        by_counts.setdefault(counts, []).append(coefficients)
    return by_counts


def check_prefix_instrument(amplitudes, suffix_dimension, order, batch_size):
    """Compare every residual-and-prefix success density block."""
    label_count = len(amplitudes)
    prefix_count = label_count // suffix_dimension
    c_q = factorial(2 * order - 1) / factorial(order - 1)
    projected = ordered_prefix_amplitudes(amplitudes, batch_size, suffix_dimension)
    entries = 0
    largest_error = 0.0

    for residual in occupations(batch_size - order, label_count):
        if max(residual) >= order:
            continue
        residual_factorials = prod(factorial(count) for count in residual)
        powered_scale = sqrt(factorial(batch_size) / (c_q * residual_factorials))
        powered_scale *= prod(amplitude**count for amplitude, count in zip(amplitudes, residual))
        prefix_profile = prefix_counts(residual, suffix_dimension)

        for prefix in range(prefix_count):
            counts = list(prefix_profile)
            counts[prefix] += order
            records = projected[tuple(counts)]
            labels = range(prefix * suffix_dimension, (prefix + 1) * suffix_dimension)
            global_vector = [powered_scale * amplitudes[label] ** order for label in labels]

            local_vectors = []
            for record in records:
                local = []
                for label in labels:
                    occupation = list(residual)
                    occupation[label] += order
                    weight = sqrt(
                        factorial(occupation[label]) / (factorial(residual[label]) * c_q)
                    )
                    local.append(weight * record[tuple(occupation)])
                local_vectors.append(local)

            for a, b in product(range(suffix_dimension), repeat=2):
                before = global_vector[a] * global_vector[b].conjugate()
                after = sum(local[a] * local[b].conjugate() for local in local_vectors)
                error = abs(before - after)
                if error > 1e-12:
                    raise AssertionError((order, batch_size, residual, prefix, a, b, error))
                largest_error = max(largest_error, error)
                entries += 1

    return entries, largest_error


def check_poisson_flags():
    """Check both rotations for all signed occupancies of the designated pair."""
    checked = 0
    for a, b in product((-1, 0, 1), repeat=2):
        occupied = a * a + b * b
        first = (a / sqrt(3) + b * sqrt(2 / 3)) ** 2
        second = (-a / sqrt(3) + b * sqrt(2 / 3)) ** 2
        for rate in (0.001, 0.1, 0.7, 1.5):
            actual = rate * first * exp(-rate * occupied) * rate * second * exp(-rate * occupied)
            b_only = (4 / 9) * rate**2 * exp(-2 * rate)
            expected = {
                (False, False): 0.0,
                (False, True): b_only,
                (True, False): b_only / 4,
                (True, True): b_only * exp(-2 * rate) / 4,
            }[bool(a), bool(b)]
            if not isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-16):
                raise AssertionError((a, b, rate, actual, expected))
            checked += 1
    return checked


def product_likelihoods(first, second):
    """Sum two real rank-one report likelihoods over signed Bernoulli occupancies."""
    absent = 0
    present_twice = 0
    for other_signs in product((-1, 0, 1), repeat=len(first) - 1):
        # Multiplying all pattern weights by 4**len(other_signs) makes them integral.
        weight = 2 ** other_signs.count(0)
        x = sum(coefficient * sign for coefficient, sign in zip(first[1:], other_signs))
        y = sum(coefficient * sign for coefficient, sign in zip(second[1:], other_signs))
        absent += weight * x**2 * y**2
        present_twice += weight * (
            (x + first[0]) ** 2 * (y + second[0]) ** 2
            + (x - first[0]) ** 2 * (y - second[0]) ** 2
        )
    return absent, present_twice


def check_product_posterior():
    """Check the two-report 2/3 inequality and a saturating example."""
    pair_vectors = tuple(product(range(-2, 3), repeat=2))
    random = Random(204)
    four_vectors = [tuple(random.randint(-4, 4) for _ in range(4)) for _ in range(64)]
    checked = 0
    for vectors in (pair_vectors, four_vectors):
        for first, second in product(vectors, repeat=2):
            absent, present_twice = product_likelihoods(first, second)
            if present_twice < absent:
                raise AssertionError((first, second, absent, present_twice))
            checked += 1

    absent, present_twice = product_likelihoods((1, sqrt(2)), (-1, sqrt(2)))
    correct_posterior = absent / (absent + present_twice / 2)
    if not isclose(correct_posterior, 2 / 3, rel_tol=1e-12):
        raise AssertionError(correct_posterior)
    return checked + 1


def main():
    entries = 0
    worst_error = 0.0
    four_amplitudes = normalize((-2 + 1j, 2j, 3 - 2j, 1 + 3j))
    for order in range(2, 5):
        root = complex_exp(2j * pi / order)
        root_amplitudes = normalize((1, root, 0, 0))
        for batch_size in range(order, order + 5):
            for source in (four_amplitudes, root_amplitudes):
                count, error = check_prefix_instrument(source, 2, order, batch_size)
                entries += count
                worst_error = max(worst_error, error)

        # Test a two-qubit suffix using four supported addresses in two prefixes.
        eight_amplitudes = normalize((1, root, 0, 0, root**2, 0, root, 0))
        for batch_size in (order, order + 1):
            count, error = check_prefix_instrument(eight_amplitudes, 4, order, batch_size)
            entries += count
            worst_error = max(worst_error, error)

    print(f"Occupation instrument: {entries} density entries, max error {worst_error:.3g}")
    print(f"Frozen-sign Poisson flag identity: {check_poisson_flags()} cases")
    print(f"Two-report product posterior: {check_product_posterior()} cases")


if __name__ == "__main__":
    main()

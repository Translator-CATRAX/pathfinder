import math

import pytest

from NGDCalculator import calculate_ngd

LOG_OF_NGD_NORMALIZER = math.log(3.5e7 * 20)


def ngd(first, second, shared):
    return calculate_ngd(math.log(first), second, shared, LOG_OF_NGD_NORMALIZER)


@pytest.mark.parametrize("first, second, shared", [
    (500, 1, 1),  # the second node's only PMID is shared
    (1, 500, 1),
    (1, 1, 1),
    (500, 40, 7),
    (40, 500, 7),
])
def test_a_pair_scores_the_same_from_either_node(first, second, shared):
    score = ngd(first, second, shared)

    assert score is not None
    assert score == ngd(second, first, shared)


def test_a_node_with_one_pmid_scores_against_the_nodes_that_share_it():
    assert ngd(1, 500, 1) == pytest.approx(math.log(500) / LOG_OF_NGD_NORMALIZER)


def test_no_shared_pmid_is_no_score():
    assert ngd(500, 40, 0) is None
    assert ngd(1, 40, 0) is None
    assert calculate_ngd(math.log(500), 0, 0, LOG_OF_NGD_NORMALIZER) is None

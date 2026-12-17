import math


def calculate_ngd(log_of_length_of_first_pmid, length_of_second_pmid, length_of_intersection, log_of_NGD_normalizer):
    """NGD of two nodes from their PMID counts and the count they share.

    The first node's count comes as its log, and the caller only passes a node
    that has PMIDs. So a log of 0 is a node with one PMID, not one with none:
    it gets a score like any other, the same one the pair gets when the nodes
    are passed the other way round.
    """
    if length_of_second_pmid == 0 or length_of_intersection == 0:
        return None

    log_of_length_of_second_element = math.log(length_of_second_pmid)
    try:
        return (max([log_of_length_of_first_pmid, log_of_length_of_second_element]) - math.log(
            length_of_intersection)) / \
            (log_of_NGD_normalizer - min([log_of_length_of_first_pmid, log_of_length_of_second_element]))
    except ValueError:
        return None

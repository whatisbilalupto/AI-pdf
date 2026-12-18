"""Unit tests for benchmarks/grader.py hardened Q&A grading."""

from benchmarks.grader import answer_matches


def test_word_boundary_blocks_substring_false_positives() -> None:
    assert not answer_matches("Use flagimage.list for image processing.", ["image.list"])
    assert answer_matches("The generated list file is image.list.", ["image.list"])

    assert not answer_matches("See Table 2.1 for details.", ["2"])
    assert not answer_matches("Retention limit is 20 days.", ["2"])
    assert answer_matches("There are 2 tiers in the policy.", ["2"])


def test_markdown_escapes_and_formatting_normalized() -> None:
    assert answer_matches(
        r"The verdict returned is `TRUST\_REVOKED` and \_mapname\_.hhc.",
        ["TRUST_REVOKED", "_mapname_.hhc"],
    )
    assert answer_matches(
        "The **rated flow** is *340.0 ± 3.5 m3/h*.",
        ["340.0", "m3/h"],
    )


def test_negation_echo_rejection() -> None:
    assert not answer_matches(
        "The value 15.20 MPa(g) is not present in the provided excerpt.",
        ["15.20 MPa(g)"],
    )
    assert not answer_matches(
        "Sorry, TRUST_REVOKED is not mentioned in the document.",
        ["TRUST_REVOKED"],
    )
    assert not answer_matches(
        "The parameter image.list was not found in the excerpt.",
        ["image.list"],
    )


def test_implied_unit_normalization() -> None:
    assert answer_matches(
        "The timeout is 2.",
        ["2 seconds"],
        question="How many seconds is the connection timeout?",
    )
    assert answer_matches(
        "The timeout is 2 seconds.",
        ["2 seconds"],
        question="How many seconds is the connection timeout?",
    )
    assert not answer_matches(
        "The timeout is 2.",
        ["2 seconds"],
        question="What is the connection timeout?",
    )

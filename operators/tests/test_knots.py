from knots.knot_binding import KnotBindingOperator
from knots.cross_pillar_knot import CrossPillarKnotOperator
from knots.triadic_closure import TriadicClosureOperator
from knots.apex_knot import ApexKnotOperator
from knots.stability_knot import StabilityKnotOperator


def test_knot_binding_operator_binds_multiple_structures():
    op = KnotBindingOperator()
    state = {"left": {}, "right": {}}

    result = op.apply(state)

    assert result.get("knot") is not None
    assert result.get("bound") is True


def test_cross_pillar_knot_operator_links_all_pillars():
    op = CrossPillarKnotOperator()
    state = {
        "phoenix": {"phase": "ignite"},
        "hydrogenesi": {"phase": "expand"},
        "the_third": {"phase": "bind"},
    }

    result = op.apply(state)

    assert result.get("cross_pillar_knot") is not None


def test_triadic_closure_operator_closes_loop():
    op = TriadicClosureOperator()
    state = {"path": ["phoenix", "hydrogenesi", "the_third"]}

    result = op.apply(state)

    assert result.get("closed") is True
    assert result.get("triadic_closure") is True


def test_apex_knot_operator_marks_apex_point():
    op = ApexKnotOperator()
    state = {"trajectory": [0, 1, 2]}

    result = op.apply(state)

    assert result.get("apex") is not None
    assert result.get("apex_marked") is True


def test_stability_knot_operator_anchors_band():
    op = StabilityKnotOperator()
    state = {"band": "narrow"}

    result = op.apply(state)

    assert result.get("stability_anchor") is not None
    assert result.get("stability_knot") is True
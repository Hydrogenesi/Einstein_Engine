from thethird.binding import BindingOperator
from thethird.convergence import ConvergenceOperator
from thethird.invariance import InvarianceOperator
from thethird.identity import IdentityOperator


def test_binding_operator_creates_knots():
    op = BindingOperator()
    state = {"a": 1, "b": 2}

    result = op.apply(state)

    assert result.get("knots") is not None
    assert result.get("bound") is True


def test_convergence_operator_merges_trajectories():
    op = ConvergenceOperator()
    state = {"trajectories": [1, 2, 3]}

    result = op.apply(state)

    assert result.get("converged") is True


def test_invariance_operator_preserves_invariants():
    op = InvarianceOperator()
    state = {"identity": "x", "version": 1}

    result = op.apply(state)

    assert result["identity"] == "x"
    assert result.get("invariants_checked") is True


def test_identity_operator_assigns_identifier():
    op = IdentityOperator()
    state = {"stable": True}

    result = op.apply(state)

    assert "identity" in result
    assert result.get("identified") is True
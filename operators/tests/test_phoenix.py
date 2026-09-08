import pytest

from phoenix.ignition import IgnitionOperator
from phoenix.asymmetry import AsymmetryOperator
from phoenix.forward_recursion import ForwardRecursionOperator
from phoenix.distinction import DistinctionOperator


def test_ignition_operator_starts_cycle_from_origin():
    op = IgnitionOperator()
    state = {"origin": True}

    result = op.apply(state)

    assert result is not state
    assert result["phase"] == "phoenix"
    assert result["ignited"] is True


def test_ignition_operator_accepts_prior_state():
    op = IgnitionOperator()
    state = {"origin": False, "cycle_id": "c1"}

    result = op.apply(state)

    assert result["cycle_id"] == "c1"
    assert result["phase"] == "phoenix"


def test_asymmetry_operator_introduces_imbalance():
    op = AsymmetryOperator()
    state = {"balance": 1.0}

    result = op.apply(state)

    assert result["balance"] != 1.0
    assert result.get("asymmetry_applied") is True


def test_forward_recursion_operator_advances_step():
    op = ForwardRecursionOperator()
    state = {"step": 0}

    result = op.apply(state)

    assert result["step"] == 1
    assert result.get("forward_recursed") is True


def test_distinction_operator_separates_states():
    op = DistinctionOperator()
    state = {
        "active": {"value": 1},
        "inactive": {"value": 1},
    }

    result = op.apply(state)

    assert result["active"] != result["inactive"]
    assert result.get("distinguished") is True
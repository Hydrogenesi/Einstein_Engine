from composite.genesis import GenesisOperator
from composite.trajectory import TrajectoryOperator
from composite.stability import StabilityOperator
from composite.identity_composite import IdentityCompositeOperator


def test_genesis_operator_runs_full_triadic_flow():
    op = GenesisOperator()
    state = {"origin": True}

    result = op.apply(state)

    assert result.get("phase") == "completed"
    assert result.get("phoenix_applied") is True
    assert result.get("hydrogenesi_applied") is True
    assert result.get("the_third_applied") is True


def test_trajectory_operator_tracks_path_across_pillars():
    op = TrajectoryOperator()
    state = {"cycle_id": "c1"}

    result = op.apply(state)

    assert result.get("trajectory") is not None
    assert result.get("tracked") is True


def test_stability_operator_evaluates_stability_band():
    op = StabilityOperator()
    state = {"history": [1, 1, 1]}

    result = op.apply(state)

    assert result.get("stability") in {"stable", "unstable", "marginal"}
    assert result.get("stability_checked") is True


def test_identity_composite_operator_manages_identity_across_cycles():
    op = IdentityCompositeOperator()
    state = {"cycles": [{"id": "a"}, {"id": "b"}]}

    result = op.apply(state)

    assert result.get("identity_map") is not None
    assert result.get("identity_composite_applied") is True
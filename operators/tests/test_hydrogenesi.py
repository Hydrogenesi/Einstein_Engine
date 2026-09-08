from hydrogenesi.expansion import ExpansionOperator
from hydrogenesi.propagation import PropagationOperator
from hydrogenesi.harmonic import HarmonicOperator
from hydrogenesi.coherence import CoherenceOperator


def test_expansion_operator_grows_structure():
    op = ExpansionOperator()
    state = {"mass": 1, "medium": []}

    result = op.apply(state)

    assert result["mass"] >= 1
    assert result.get("expanded") is True


def test_propagation_operator_moves_signal_along_channel():
    op = PropagationOperator()
    state = {"signal": "alpha", "channels": ["c1"]}

    result = op.apply(state)

    assert result.get("propagated") is True
    assert result["signal"] == "alpha"


def test_harmonic_operator_models_concurrent_cycles():
    op = HarmonicOperator()
    state = {"cycles": ["a", "b"]}

    result = op.apply(state)

    assert result.get("harmonics") is not None
    assert isinstance(result["harmonics"], (list, dict))


def test_coherence_operator_marks_coherent_state():
    op = CoherenceOperator()
    state = {"structure": {"nodes": 2}, "stable": True}

    result = op.apply(state)

    assert result.get("coherent") is True
    assert result.get("unstable") is not True


def test_coherence_operator_marks_incoherent_state():
    op = CoherenceOperator()
    state = {"structure": None}

    result = op.apply(state)

    assert result.get("coherent") is False or result.get("unstable") is True
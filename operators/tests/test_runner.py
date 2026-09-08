from runner.cycles import run_cycle
from runner.state_machine import StateMachine
from runner.engine import Engine


def test_run_cycle_executes_full_cycle():
    state = {"origin": True}

    result = run_cycle(state)

    assert result is not None
    assert result.get("cycle_complete") is True


def test_state_machine_transitions_through_phases():
    sm = StateMachine(initial_state={"origin": True})

    first = sm.step()
    second = sm.step()
    third = sm.step()

    assert first["phase"] == "phoenix"
    assert second["phase"] == "hydrogenesi"
    assert third["phase"] == "the_third"


def test_engine_runs_single_cycle_end_to_end():
    engine = Engine()
    result = engine.run({"origin": True})

    assert result.get("cycle_complete") is True
    assert result.get("identity") is not None


def test_engine_preserves_state_across_steps():
    engine = Engine()
    result = engine.run({"origin": True, "payload": "x"})

    assert result["payload"] == "x"
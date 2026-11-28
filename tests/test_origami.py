import pytest
import game.origami as mod

CASES = [
    ("org_fold_sweep", (1,)),
    ("org_solve_order", (1,)),
    ("org_patch_generation", (1,)),
    ("org_corner_reset", (1,)),
    ("org_paper_scale", (1,)),
    ("org_replay_clock", (1,)),
    ("org_fold_graph", (1,)),
    ("load_origami", (1,)),
    ("build_origami", (1,)),
    ("step_origami", (1,)),
    ("validate_origami", (1,)),
    ("metrics_origami", (1,)),
    ("audit_origami", (1,)),
    ("fallback_origami", (1,)),
    ("determinism_origami", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None

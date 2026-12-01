import pytest
import full.acctswitch as mod

CASES = [
    ("acc_partition", (1,)),
    ("acc_token_bind", (1,)),
    ("acc_cache_prefix", (1,)),
    ("acc_logout_cleanup", (1,)),
    ("acc_route_notify", (1,)),
    ("acc_switch_txn", (1,)),
    ("load_acctswitch", (1,)),
    ("build_acctswitch", (1,)),
    ("render_acctswitch", (1,)),
    ("validate_acctswitch", (1,)),
    ("metrics_acctswitch", (1,)),
    ("audit_acctswitch", (1,)),
    ("fallback_acctswitch", (1,)),
    ("determinism_acctswitch", (1,)),
    ("replay_acctswitch", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None

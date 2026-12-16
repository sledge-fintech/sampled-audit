def test_scope():
    from sampled_audit.guide import scope
    assert "vault" in scope()

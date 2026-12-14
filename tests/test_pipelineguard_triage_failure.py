def test_pipelineguard_detects_intentional_failure():
    assert "expected" == "actual", "intentional failure for PipelineGuard triage validation"

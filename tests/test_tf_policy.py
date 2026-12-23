from pathlib import Path

def test_security_guardrails_present():
    hcl = Path("main.tf").read_text(encoding="utf-8")
    assert "block_public_acls       = true" in hcl
    assert "restrict_public_buckets = true" in hcl
    assert 'sse_algorithm = "AES256"' in hcl
    assert "deadLetterTargetArn" in hcl
    assert 'Action = "*"' not in hcl

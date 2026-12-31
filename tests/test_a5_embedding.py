from galois_su3_lab.finite_groups.embedding import (
    a5_generators,
    verify_su3_embedding,
)


def test_a5_embedding_verifies() -> None:
    result = verify_su3_embedding(a5_generators(), order=60)
    assert result["passed"] is True
    assert result["order"] == 60

import pytest


@pytest.mark.unit
def test_app_import() -> None:
    import app

    assert app.__name__ == "app"

from collections.abc import Iterator

import pytest
from flask.testing import FlaskClient

from app import create_app
from app.repositories.item_repository import get_item_repository


@pytest.fixture
def client() -> Iterator[FlaskClient]:
    get_item_repository().clear()
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client
    get_item_repository().clear()

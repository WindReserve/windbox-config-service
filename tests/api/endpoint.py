

from typing import Any, Dict, List, Tuple

import pytest
from fastapi.testclient import TestClient

from app.dependencies import get_settings
from app.main import app as fa_app


@pytest.mark.usefixtures("get_settings_override", "db")
class BaseTestEndpoint():
    """
    Base test class for regular CRUD API endpoint

    Arguments:
    create_obj_cls -- Pydantic model of the endpoint to be tested
    """
    create_obj_cls: Any
    create_data: Dict
    update_data: Dict
    init_data: List[Tuple[Any, Dict]]
    endpoint: str

    @pytest.fixture
    def client(self, get_settings_override):
        fa_app.dependency_overrides[get_settings] = lambda: get_settings_override  # noqa E501
        yield TestClient(fa_app)

    @pytest.fixture
    def create_obj(self, db):

        def _create(create_data):
            instances = []
            if hasattr(self, "init_data"):
                instances = [d[0](**d[1]) for d in self.init_data]

            obj = self.create_obj_cls(
                **create_data
            )

            instances.append(obj)

            db.begin()
            db.add_all(instances)
            db.commit()

            yield obj
            db.rollback()

        return _create

    def test__create(self, client, db, test_input, expected):
        response = client.post(f"{self.endpoint}/", json=test_input)

        assert response.status_code == expected["http"]
        data = response.json()

        if expected["http"] == 200:
            for key in test_input.keys():
                assert data[key] == test_input[key]

            assert "id" in data
            obj_id = data["id"]

            db_obj = db.query(
                self.create_obj_cls).filter(
                self.create_obj_cls.id == obj_id).first()

            for key in test_input.keys():
                assert str(getattr(db_obj, key)) == str(test_input[key])

            assert data["id"] == obj_id

    def test__list(self, client, create_obj, test_input, expected):
        obj = create_obj(test_input).__next__()
        response = client.get(self.endpoint)

        assert response.status_code == expected["http"]

        data = response.json()
        assert len(data) == expected["len"]

        # TODO: create fixture to compare data to create_obj
        for key in self.create_obj_cls.__table__.columns.keys():
            assert str(data[expected["len"] - 1][key]
                       ) == str(getattr(obj, key))

    def test__read(
            self,
            client,
            create_obj,
            initial_data,
            test_input,
            expected):
        obj = create_obj(initial_data).__next__()
        response = client.get(f"{self.endpoint}/{test_input}")
        assert response.status_code == expected["http"]

        if expected["http"] == 200:
            data = response.json()

            # TODO: use same fixture as in test__list
            for key in self.create_obj_cls.__table__.columns.keys():
                assert str(data[key]) == str(getattr(obj, key))

    def test__update(
            self,
            client,
            db,
            create_obj,
            initial_data,
            test_input,
            expected):
        obj = create_obj(initial_data).__next__()
        response = client.put(
            f"{self.endpoint}/{test_input['id']}",
            json=test_input["update_data"])

        assert response.status_code == expected

        if expected == 200:
            data = response.json()

            assert data["id"] == obj.id

            for key in test_input["update_data"].keys():
                assert data[key] == test_input["update_data"][key]

            # TODO: refactor to check in dn imstead of using GET
            # db_obj = db.query(self.obj_cls).filter(
            #     self.obj_cls.id == obj.id).first()
            response = client.get(f"{self.endpoint}/{obj.id}")

            assert response.status_code == 200

            data = response.json()

            assert data["id"] == obj.id

            for key in test_input["update_data"].keys():
                # assert str(getattr(db_obj, key)) == str(test_input[key])
                assert data[key] == test_input["update_data"][key]

    def test__delete(
            self,
            client,
            create_obj,
            initial_data,
            test_input,
            expected):
        obj_id = create_obj(initial_data).__next__().id
        response = client.delete(f"{self.endpoint}/{test_input['id']}")
        assert response.status_code == expected

        if expected == 204:
            # TODO: refactor to check in dn imstead of using GET
            response = client.get(f"{self.endpoint}/{obj_id}")
            assert response.status_code == 404

            response = client.get(self.endpoint)
            assert response.status_code == 200
            data = response.json()
            assert len(data) == 0

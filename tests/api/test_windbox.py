import pytest

from app.models.models_windbox import Windbox
from tests.api.endpoint import BaseTestEndpoint


class TestWindbox(BaseTestEndpoint):
    create_data = {"hostname": "windbox01.windreserve.de"}
    update_data = {"hostname": "windbox02.windreserve.de"}
    endpoint = "/windbox"
    create_obj_cls = Windbox

    @pytest.mark.parametrize(
        "test_input,expected",
        [
            ({"hostname": "windbox01.windreserve.de"}, {
                "http": 200
            }),
            ({"hostnme": "windbox01.windreserve.de"}, {
                "http": 422
            })
        ]
    )
    def test__create(self, client, db, test_input, expected):
        return super().test__create(client, db, test_input, expected)

    @pytest.mark.parametrize(
        "test_input,expected",
        [
            ({"hostname": "windbox01.windreserve.de"}, {
                "http": 200,
                "len": 1
            })
        ]
    )
    def test__list(self, client, create_obj, test_input, expected):
        return super().test__list(client, create_obj, test_input, expected)

    @pytest.mark.parametrize(
        "initial_data,test_input,expected",
        [
            (
                {"hostname": "windbox01.windreserve.de"},
                1,
                {
                    "http": 200,
                }
            )
        ]
    )
    def test__read(
            self,
            client,
            create_obj,
            initial_data,
            test_input,
            expected):
        return super().test__read(
            client, create_obj, initial_data, test_input, expected)

    @pytest.mark.parametrize(
        "initial_data,test_input,expected",
        [
            (
                {"hostname": "windbox01.windreserve.de"},
                {"id": 1, "update_data": {
                    "hostname": "windbox02.windreserve.de"}},
                200
            ),
            (
                {"hostname": "windbox01.windreserve.de"},
                {"id": 1, "update_data": {
                    "hostnme": "windbox02.windreserve.de"}},
                422
            ),
            (
                {"hostname": "windbox01.windreserve.de"},
                {"id": 2, "update_data": {
                    "hostname": "windbox02.windreserve.de"}},
                404
            )
        ]
    )
    def test__update(
            self,
            client,
            db,
            create_obj,
            initial_data,
            test_input,
            expected):
        return super().test__update(
            client,
            db,
            create_obj,
            initial_data,
            test_input,
            expected)

    @pytest.mark.parametrize(
        "initial_data,test_input,expected",
        [
            (
                {"hostname": "windbox01.windreserve.de"},
                {"id": 1},
                204
            ),
            (
                {"hostname": "windbox01.windreserve.de"},
                {"id": 2},
                404
            ),
        ]
    )
    def test__delete(
            self,
            client,
            create_obj,
            initial_data,
            test_input,
            expected):
        return super().test__delete(
            client, create_obj, initial_data, test_input, expected)

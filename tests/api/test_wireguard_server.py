import pytest

from app.models.models_wireguard import WireguardServerConfig
from tests.api.endpoint import BaseTestEndpoint


class TestWireguardServer(BaseTestEndpoint):

    endpoint = "/wireguard-server"
    create_obj_cls = WireguardServerConfig

    @pytest.mark.parametrize(
        "test_input,expected",
        [
            ({
                "organisation_id": 1,
                "wireguard_ip": "10.20.15.1",
                "wireguard_endpoint": "vpn.example.com:51820"
            }, {"http": 200}),
            ({
                "organisation_id": 1,
            }, {
                "http": 422
            })
        ]
    )
    def test__create(self, client, db, test_input, expected):
        return super().test__create(client, db, test_input, expected)

    @pytest.mark.parametrize(
        "test_input,expected",
        [
            ({
                "organisation_id": 1,
                "wireguard_ip": "10.20.15.1",
                "wireguard_endpoint": "vpn.example.com:51820"
            }, {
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
                {
                    "organisation_id": 1,
                    "wireguard_ip": "10.20.15.1",
                    "wireguard_endpoint": "vpn.example.com:51820"
                },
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
                {
                    "organisation_id": 1,
                    "wireguard_ip": "10.20.15.1",
                    "wireguard_endpoint": "vpn.example.com:51820"
                },
                {
                    "id": 1,
                    "update_data": {
                        "organisation_id": 1,
                        "wireguard_ip": "10.20.15.2",
                        "wireguard_endpoint": "vpn.example.com:51820"
                    }},
                200
            ),
            (
                {
                    "organisation_id": 1,
                    "wireguard_ip": "10.20.15.1",
                    "wireguard_endpoint": "vpn.example.com:51820"
                },
                {"id": 1, "update_data": {"wireguard_ip": "10.20.15.1"}},
                422
            ),
            (
                {
                    "organisation_id": 1,
                    "wireguard_ip": "10.20.15.1",
                    "wireguard_endpoint": "vpn.example.com:51820"
                },
                {"id": 2, "update_data": {
                    "organisation_id": 1,
                    "wireguard_ip": "10.20.15.1",
                    "wireguard_endpoint": "vpn.example.com:51820"
                }},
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
                {
                    "organisation_id": 1,
                    "wireguard_ip": "10.20.15.1",
                    "wireguard_endpoint": "vpn.example.com:51820"
                },
                {"id": 1},
                204
            ),
            (
                {
                    "organisation_id": 1,
                    "wireguard_ip": "10.20.15.1",
                    "wireguard_endpoint": "vpn.example.com:51820"
                },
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

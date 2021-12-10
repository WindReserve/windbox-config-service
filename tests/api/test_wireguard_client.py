import pytest

from app.models.models_windbox import Windbox
from app.models.models_wireguard import (WireguardClientConfig,
                                         WireguardNatRule,
                                         WireguardServerConfig)
from tests.api.endpoint import BaseTestEndpoint
from tests.data import windbox, wireguard_client


class TestWireguardClient(BaseTestEndpoint):
    endpoint = "/wireguard-client"
    create_obj_cls = WireguardClientConfig
    init_data = [
        (Windbox, windbox.initial_entries[0]),
        (WireguardServerConfig, wireguard_client.initial_entries[0])
    ]

    # TODO: fix interal server error 500
    # Seems to happen for db errors
    # --> also fix in endpoint to return sensible errors
    @pytest.mark.skip(
        reason="Test currently throws 500 internal server error, investigating"
    )
    @pytest.mark.parametrize(
        "test_input,expected",
        [
            ({
                "ip_address": "10.11.12.13",
                "windbox_id": 1,
                "wg_server_config_id": 1
            }, {
                "http": 200
            }),
            ({"ip_address": "10.11.12.13"}, {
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
                "ip_address": "10.11.12.13",
                "windbox_id": 1,
                "wg_server_config_id": 1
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
            ({
                "ip_address": "10.11.12.13",
                "windbox_id": 1,
                "wg_server_config_id": 1
            }, 1, {
                "http": 200,
            }),
            ({
                "ip_address": "10.11.12.13",
                "windbox_id": 1,
                "wg_server_config_id": 1
            }, 2, {
                "http": 404,
            })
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

    @pytest.mark.skip(reason="Test not yet updated")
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
                {
                    "ip_address": "10.11.12.13",
                    "windbox_id": 1,
                    "wg_server_config_id": 1
                },
                {"id": 1},
                204
            ),
            (
                {
                    "ip_address": "10.11.12.13",
                    "windbox_id": 1,
                    "wg_server_config_id": 1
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


# class TestWireguardNatRule(BaseTestEndpoint):
#     create_data = {
#       "source_address": "192.168.178.2/32",
#       "destination_address": "192.168.178.1/32",
#       "wg_client_config_id": 1
#     }
#     update_data = {
#       "source_address": "192.168.178.2/32",
#       "destination_address": "192.168.178.1/32",
#       "wg_client_config_id": 1
#     }
#     endpoint = "/nat-rule"
#     create_obj_cls = WireguardNatRule
    # init_data = [
    #     (Windbox, windbox.initial_entries[0])
    # ]


class TestWireguardNatRuleNested(BaseTestEndpoint):
    create_data = {
        "source_address": "192.168.178.2/32",
        "destination_address": "192.168.178.1/32",
        "wg_client_config_id": 1
    }

    update_data = {
        "source_address": "192.168.179.2/32",
        "destination_address": "192.168.179.1/32",
        "wg_client_config_id": 1
    }

    dependent_data = {
        "ip_address": "198.51.100.42",
        "allowed_ips": [
            "198.51.100.0/24"
        ],
        "nat_rules": [],
        "windbox_id": 1,
        "wg_server_config_id": 1
    }

    endpoint = "/wireguard-client/1/nat-rules"
    create_obj_cls = WireguardNatRule

    # TODO: refactor into BaseDependentTestEndpoint
    @pytest.fixture
    def create_dependent_obj(self, db):
        obj = WireguardClientConfig(**self.dependent_data)
        db.begin()
        db.add(obj)
        db.commit()
        yield obj
        db.rollback()

    @pytest.mark.skip(reason="Test not yet updated to reflect db schema")
    def test__create(self, client, db, create_dependent_obj):

        return super().test__create(client, db)

    @pytest.mark.skip(reason="Test not yet updated to reflect db schema")
    def test__list(self, client, create_obj, create_dependent_obj):
        return super().test__list(client, create_obj)

    @pytest.mark.skip(reason="Test not yet updated to reflect db schema")
    def test__read(self, client, create_obj, create_dependent_obj):
        return super().test__read(client, create_obj)

    @pytest.mark.skip(reason="Test not yet updated to reflect db schema")
    def test__update(self, client, db, create_obj, create_dependent_obj):
        return super().test__update(client, db, create_obj)

    @pytest.mark.skip(reason="Test not yet updated to reflect db schema")
    def test__delete(self, client, create_obj, create_dependent_obj):
        return super().test__delete(client, create_obj)

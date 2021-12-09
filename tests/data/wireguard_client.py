from sqlalchemy_utils.types import ip_address
from app.models.models_wireguard import WireguardServerConfig, WireguardNatRule, WindparkSubnetClient, WireguardClientConfig, WireguardClientSubnet

initial_entries = [
    {
        # WireguardServerConfig
        "organisation_id": 1,
        "wireguard_ip": "10.0.0.0",
        "wireguard_endpoint": "vpn.example.com:15820"
    },
    {
        # WireguardClientConfig
        "ip_address": "10.0.0.1",
        "windbox_id": 1,
        "wg_server_config_id": 1
    },
    {
        # WireguardNatRule
        "source_address": "10.0.1.0/24",
        "destination_address": "192.168.178.15",
        "wg_client_config_id": 1
    },
    {
        # WireguardClientSubnet
        "wg_client_config_id": 1
    },
    {
        # WindparSubnetClient
        "name": "trubine-control",
        "wg_client_config_id": 1
    }
]

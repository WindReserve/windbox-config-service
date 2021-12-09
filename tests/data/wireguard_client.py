from sqlalchemy_utils.types import ip_address
from app.models.models_wireguard import WireguardServerConfig, WireguardNatRule, WindparkSubnetClient, WireguardClientConfig, WireguardClientSubnet

initial_entries = [
    WireguardServerConfig(
        id=1,
        organisation_id=1,
        wireguard_ip="10.0.0.0",
        wireguard_endpoint="vpn.example.com:15820"
    ),
    WireguardClientConfig(
        id=1,
        ip_address="10.0.0.1",
        windbox_id=1,
        wg_server_config_id=1
    ),
    WireguardNatRule(
        id=1,
        source_address="10.0.1.52",
        destination_address="192.168.178.15",
        wg_client_config_id=1,
    ),
    WireguardClientSubnet(
        id=1,
        wg_client_config_id=1,
    ),
    WindparkSubnetClient(
        id=1,
        name="turbine-control",
        wg_client_subnet_id=1
    )
]

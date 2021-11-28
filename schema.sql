CREATE TABLE alembic_version (
	version_num VARCHAR(32) NOT NULL, 
	CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num)
);
CREATE TABLE windboxes (
	id INTEGER NOT NULL, 
	hostname VARCHAR, 
	PRIMARY KEY (id)
);
CREATE INDEX ix_windboxes_id ON windboxes (id);
CREATE TABLE wg_nat_rules (
	id INTEGER NOT NULL, 
	source_address VARCHAR(50), 
	destination_address VARCHAR(50), 
	wg_client_config_id INTEGER, 
	PRIMARY KEY (id), 
	FOREIGN KEY(wg_client_config_id) REFERENCES wg_client_configs (id)
);
CREATE INDEX ix_wg_nat_rules_id ON wg_nat_rules (id);
CREATE TABLE wg_server_configs (
	id INTEGER NOT NULL, 
	organisation_id INTEGER, 
	wireguard_ip VARCHAR(50), 
	wireguard_endpoint VARCHAR, 
	PRIMARY KEY (id)
);
CREATE INDEX ix_wg_server_configs_id ON wg_server_configs (id);
CREATE TABLE IF NOT EXISTS "wg_client_configs" (
	id INTEGER NOT NULL, 
	ip_address VARCHAR, 
	allowed_ips TEXT, 
	windbox_id INTEGER, 
	wg_server_config_id INTEGER, 
	PRIMARY KEY (id), 
	CONSTRAINT fk__wireguard_client_config__windboxes FOREIGN KEY(windbox_id) REFERENCES windboxes (id), 
	CONSTRAINT fk__wireguard_client_config__wireguard_server_configs FOREIGN KEY(wg_server_config_id) REFERENCES wg_server_configs (id)
);
CREATE INDEX ix_wg_client_configs_id ON wg_client_configs (id);

--
-- PostgreSQL database dump
--

-- Dumped from database version 13.2 (Debian 13.2-1.pgdg100+1)
-- Dumped by pg_dump version 14.1

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: metricstypes; Type: TYPE; Schema: public; Owner: postgres
--

CREATE TYPE metricstypes AS ENUM (
    'one',
    'two',
    'three'
);


ALTER TYPE metricstypes OWNER TO postgres;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: alembic_version; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE alembic_version (
    version_num character varying(32) NOT NULL
);


ALTER TABLE alembic_version OWNER TO postgres;

--
-- Name: prometheus_target_configs; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE prometheus_target_configs (
    id integer NOT NULL,
    metrics_type metricstypes NOT NULL,
    metrics_endpoint character varying,
    windbox_id integer
);


ALTER TABLE prometheus_target_configs OWNER TO postgres;

--
-- Name: prometheus_target_configs_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE prometheus_target_configs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE prometheus_target_configs_id_seq OWNER TO postgres;

--
-- Name: prometheus_target_configs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE prometheus_target_configs_id_seq OWNED BY prometheus_target_configs.id;


--
-- Name: wg_client_configs; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE wg_client_configs (
    id integer NOT NULL,
    windbox_id integer,
    wg_server_config_id integer,
    ip_address inet NOT NULL,
    CONSTRAINT ck__wireguard_client_config_ip_address CHECK (((ip_address)::text ~ '^(10\.(25[0-5]\.|2[0-4]\d\.|[01]?\d{0,2}\.?){3})|(172\.(1[6-9]|2\d|3[01])\.(25[0-5]\.|2[0-4]\d\.|[01]?\d{0,2}\.?){2})|(192\.168\.(25[0-5]\.|2[0-4]\d\.|[01]?\d{0,2}\.?){2})$'::text))
);


ALTER TABLE wg_client_configs OWNER TO postgres;

--
-- Name: wg_client_configs_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE wg_client_configs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE wg_client_configs_id_seq OWNER TO postgres;

--
-- Name: wg_client_configs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE wg_client_configs_id_seq OWNED BY wg_client_configs.id;


--
-- Name: wg_client_subnets; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE wg_client_subnets (
    id integer NOT NULL,
    wg_client_config_id integer
);


ALTER TABLE wg_client_subnets OWNER TO postgres;

--
-- Name: wg_client_subnets_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE wg_client_subnets_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE wg_client_subnets_id_seq OWNER TO postgres;

--
-- Name: wg_client_subnets_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE wg_client_subnets_id_seq OWNED BY wg_client_subnets.id;


--
-- Name: wg_nat_rules; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE wg_nat_rules (
    id integer NOT NULL,
    source_address character varying(50),
    destination_address character varying(50),
    wg_client_config_id integer
);


ALTER TABLE wg_nat_rules OWNER TO postgres;

--
-- Name: wg_nat_rules_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE wg_nat_rules_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE wg_nat_rules_id_seq OWNER TO postgres;

--
-- Name: wg_nat_rules_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE wg_nat_rules_id_seq OWNED BY wg_nat_rules.id;


--
-- Name: wg_server_configs; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE wg_server_configs (
    id integer NOT NULL,
    organisation_id integer,
    wireguard_ip character varying(50),
    wireguard_endpoint character varying
);


ALTER TABLE wg_server_configs OWNER TO postgres;

--
-- Name: wg_server_configs_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE wg_server_configs_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE wg_server_configs_id_seq OWNER TO postgres;

--
-- Name: wg_server_configs_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE wg_server_configs_id_seq OWNED BY wg_server_configs.id;


--
-- Name: windboxes; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE windboxes (
    id integer NOT NULL,
    hostname character varying
);


ALTER TABLE windboxes OWNER TO postgres;

--
-- Name: windboxes_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE windboxes_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE windboxes_id_seq OWNER TO postgres;

--
-- Name: windboxes_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE windboxes_id_seq OWNED BY windboxes.id;


--
-- Name: wp_subnet_clients; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE wp_subnet_clients (
    id integer NOT NULL,
    name character varying(50),
    wg_client_subnet_id integer
);


ALTER TABLE wp_subnet_clients OWNER TO postgres;

--
-- Name: wp_subnet_clients_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE wp_subnet_clients_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER TABLE wp_subnet_clients_id_seq OWNER TO postgres;

--
-- Name: wp_subnet_clients_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE wp_subnet_clients_id_seq OWNED BY wp_subnet_clients.id;


--
-- Name: prometheus_target_configs id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY prometheus_target_configs ALTER COLUMN id SET DEFAULT nextval('prometheus_target_configs_id_seq'::regclass);


--
-- Name: wg_client_configs id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wg_client_configs ALTER COLUMN id SET DEFAULT nextval('wg_client_configs_id_seq'::regclass);


--
-- Name: wg_client_subnets id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wg_client_subnets ALTER COLUMN id SET DEFAULT nextval('wg_client_subnets_id_seq'::regclass);


--
-- Name: wg_nat_rules id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wg_nat_rules ALTER COLUMN id SET DEFAULT nextval('wg_nat_rules_id_seq'::regclass);


--
-- Name: wg_server_configs id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wg_server_configs ALTER COLUMN id SET DEFAULT nextval('wg_server_configs_id_seq'::regclass);


--
-- Name: windboxes id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY windboxes ALTER COLUMN id SET DEFAULT nextval('windboxes_id_seq'::regclass);


--
-- Name: wp_subnet_clients id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wp_subnet_clients ALTER COLUMN id SET DEFAULT nextval('wp_subnet_clients_id_seq'::regclass);


--
-- Name: alembic_version alembic_version_pkc; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY alembic_version
    ADD CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num);


--
-- Name: prometheus_target_configs prometheus_target_configs_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY prometheus_target_configs
    ADD CONSTRAINT prometheus_target_configs_pkey PRIMARY KEY (id);


--
-- Name: wg_client_configs wg_client_configs_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wg_client_configs
    ADD CONSTRAINT wg_client_configs_pkey PRIMARY KEY (id);


--
-- Name: wg_client_subnets wg_client_subnets_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wg_client_subnets
    ADD CONSTRAINT wg_client_subnets_pkey PRIMARY KEY (id);


--
-- Name: wg_nat_rules wg_nat_rules_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wg_nat_rules
    ADD CONSTRAINT wg_nat_rules_pkey PRIMARY KEY (id);


--
-- Name: wg_server_configs wg_server_configs_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wg_server_configs
    ADD CONSTRAINT wg_server_configs_pkey PRIMARY KEY (id);


--
-- Name: windboxes windboxes_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY windboxes
    ADD CONSTRAINT windboxes_pkey PRIMARY KEY (id);


--
-- Name: wp_subnet_clients wp_subnet_clients_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wp_subnet_clients
    ADD CONSTRAINT wp_subnet_clients_pkey PRIMARY KEY (id);


--
-- Name: ix_prometheus_target_configs_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_prometheus_target_configs_id ON prometheus_target_configs USING btree (id);


--
-- Name: ix_wg_client_configs_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_wg_client_configs_id ON wg_client_configs USING btree (id);


--
-- Name: ix_wg_client_subnets_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_wg_client_subnets_id ON wg_client_subnets USING btree (id);


--
-- Name: ix_wg_nat_rules_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_wg_nat_rules_id ON wg_nat_rules USING btree (id);


--
-- Name: ix_wg_server_configs_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_wg_server_configs_id ON wg_server_configs USING btree (id);


--
-- Name: ix_windboxes_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_windboxes_id ON windboxes USING btree (id);


--
-- Name: ix_wp_subnet_clients_id; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX ix_wp_subnet_clients_id ON wp_subnet_clients USING btree (id);


--
-- Name: prometheus_target_configs fk__prometheus_target_config__windboxes; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY prometheus_target_configs
    ADD CONSTRAINT fk__prometheus_target_config__windboxes FOREIGN KEY (windbox_id) REFERENCES windboxes(id);


--
-- Name: wg_client_configs fk__wireguard_client_config__windboxes; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wg_client_configs
    ADD CONSTRAINT fk__wireguard_client_config__windboxes FOREIGN KEY (windbox_id) REFERENCES windboxes(id);


--
-- Name: wg_client_configs fk__wireguard_client_config__wireguard_server_configs; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wg_client_configs
    ADD CONSTRAINT fk__wireguard_client_config__wireguard_server_configs FOREIGN KEY (wg_server_config_id) REFERENCES wg_server_configs(id);


--
-- Name: wg_client_subnets wg_client_subnets_wg_client_config_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wg_client_subnets
    ADD CONSTRAINT wg_client_subnets_wg_client_config_id_fkey FOREIGN KEY (wg_client_config_id) REFERENCES wg_client_configs(id);


--
-- Name: wg_nat_rules wg_nat_rules_wg_client_config_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wg_nat_rules
    ADD CONSTRAINT wg_nat_rules_wg_client_config_id_fkey FOREIGN KEY (wg_client_config_id) REFERENCES wg_client_configs(id);


--
-- Name: wp_subnet_clients wp_subnet_clients_wg_client_subnet_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY wp_subnet_clients
    ADD CONSTRAINT wp_subnet_clients_wg_client_subnet_id_fkey FOREIGN KEY (wg_client_subnet_id) REFERENCES wg_client_subnets(id);


--
-- PostgreSQL database dump complete
--


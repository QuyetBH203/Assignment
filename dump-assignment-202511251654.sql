--
-- PostgreSQL database dump
--

\restrict exUxKBbEkcnH1QTaeEAZbwPZn0ocx8r7DO88mYSEKBp17v9WuLJibJ6CbXywQfz

-- Dumped from database version 17.6 (Ubuntu 17.6-2.pgdg24.04+1)
-- Dumped by pg_dump version 17.6 (Ubuntu 17.6-2.pgdg24.04+1)

-- Started on 2025-11-25 16:54:48 +07

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- TOC entry 2 (class 3079 OID 41010)
-- Name: pg_trgm; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS pg_trgm WITH SCHEMA public;


--
-- TOC entry 3526 (class 0 OID 0)
-- Dependencies: 2
-- Name: EXTENSION pg_trgm; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION pg_trgm IS 'text similarity measurement and index searching based on trigrams';


--
-- TOC entry 881 (class 1247 OID 40966)
-- Name: employee_status; Type: TYPE; Schema: public; Owner: postgres
--

CREATE TYPE public.employee_status AS ENUM (
    'ACTIVE',
    'NOT_STARTED',
    'TERMINATED'
);


ALTER TYPE public.employee_status OWNER TO postgres;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 221 (class 1259 OID 40985)
-- Name: employees; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.employees (
    id integer NOT NULL,
    organization_id integer NOT NULL,
    first_name character varying(100) NOT NULL,
    last_name character varying(100) NOT NULL,
    email character varying(255) NOT NULL,
    phone character varying(50),
    department character varying(100),
    location character varying(100),
    "position" character varying(100),
    status public.employee_status DEFAULT 'ACTIVE'::public.employee_status NOT NULL,
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone DEFAULT now(),
    company character varying(100)
);


ALTER TABLE public.employees OWNER TO postgres;

--
-- TOC entry 220 (class 1259 OID 40984)
-- Name: employees_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.employees_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.employees_id_seq OWNER TO postgres;

--
-- TOC entry 3527 (class 0 OID 0)
-- Dependencies: 220
-- Name: employees_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.employees_id_seq OWNED BY public.employees.id;


--
-- TOC entry 219 (class 1259 OID 40974)
-- Name: organizations; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.organizations (
    id integer NOT NULL,
    name character varying(255) NOT NULL,
    code character varying(50) NOT NULL,
    created_at timestamp without time zone DEFAULT now(),
    updated_at timestamp without time zone DEFAULT now(),
    column_config jsonb DEFAULT '{}'::jsonb
);


ALTER TABLE public.organizations OWNER TO postgres;

--
-- TOC entry 218 (class 1259 OID 40973)
-- Name: organizations_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

CREATE SEQUENCE public.organizations_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


ALTER SEQUENCE public.organizations_id_seq OWNER TO postgres;

--
-- TOC entry 3528 (class 0 OID 0)
-- Dependencies: 218
-- Name: organizations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: postgres
--

ALTER SEQUENCE public.organizations_id_seq OWNED BY public.organizations.id;


--
-- TOC entry 3350 (class 2604 OID 40988)
-- Name: employees id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.employees ALTER COLUMN id SET DEFAULT nextval('public.employees_id_seq'::regclass);


--
-- TOC entry 3346 (class 2604 OID 40977)
-- Name: organizations id; Type: DEFAULT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.organizations ALTER COLUMN id SET DEFAULT nextval('public.organizations_id_seq'::regclass);


--
-- TOC entry 3520 (class 0 OID 40985)
-- Dependencies: 221
-- Data for Name: employees; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.employees (id, organization_id, first_name, last_name, email, phone, department, location, "position", status, created_at, updated_at, company) FROM stdin;
1	1	John	Doe	john.doe1@org1.com	0901000001	Engineering	Hanoi	Backend Developer	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Tech Startup Inc
2	1	Emma	Tran	emma.tran1@org1.com	0901000002	Engineering	Hanoi	Frontend Developer	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Tech Startup Inc
3	1	Liam	Nguyen	liam.nguyen1@org1.com	0901000003	Product	HCM	Product Owner	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Tech Startup Inc
4	1	Olivia	Le	olivia.le1@org1.com	0901000004	HR	Hanoi	HR Specialist	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Tech Startup Inc
5	1	Noah	Pham	noah.pham1@org1.com	0901000005	Finance	Danang	Accountant	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Tech Startup Inc
6	1	Ava	Hoang	ava.hoang1@org1.com	0901000006	Marketing	HCM	Marketing Executive	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Tech Startup Inc
7	1	Mason	Vu	mason.vu1@org1.com	0901000007	Sales	Hanoi	Sales Executive	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Tech Startup Inc
8	1	Sophia	Bui	sophia.bui1@org1.com	0901000008	Engineering	Danang	DevOps Engineer	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Tech Startup Inc
9	1	Lucas	Dao	lucas.dao1@org1.com	0901000009	Support	HCM	Support Engineer	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Tech Startup Inc
10	1	Mia	Dinh	mia.dinh1@org1.com	0901000010	Product	Hanoi	Business Analyst	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Tech Startup Inc
11	2	Ethan	Smith	ethan.smith1@org2.com	0902000001	Production	Hai Phong	Supervisor	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Manufacturing Co
12	2	Isabella	Brown	isabella.brown1@org2.com	0902000002	Production	Hai Phong	Operator	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Manufacturing Co
13	2	James	Johnson	james.johnson1@org2.com	0902000003	Logistics	Hanoi	Logistics Officer	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Manufacturing Co
14	2	Charlotte	Williams	charlotte.williams1@org2.com	0902000004	Quality	HCM	Quality Control	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Manufacturing Co
15	2	Benjamin	Jones	benjamin.jones1@org2.com	0902000005	Warehouse	Hanoi	Warehouse Staff	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Manufacturing Co
16	2	Amelia	Garcia	amelia.garcia1@org2.com	0902000006	Production	HCM	Operator	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Manufacturing Co
17	2	Henry	Miller	henry.miller1@org2.com	0902000007	Maintenance	Danang	Technician	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Manufacturing Co
18	2	Grace	Davis	grace.davis1@org2.com	0902000008	Administration	Hanoi	Admin Assistant	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Manufacturing Co
19	2	Alexander	Martinez	alex.martinez1@org2.com	0902000009	Logistics	Hai Phong	Logistics Coordinator	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Manufacturing Co
20	2	Harper	Hernandez	harper.hernandez1@org2.com	0902000010	Production	Hanoi	Shift Leader	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Manufacturing Co
21	3	Daniel	Lopez	daniel.lopez1@org3.com	0903000001	IT	Hanoi	System Admin	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Enterprise Corp
22	3	Victoria	Gonzalez	victoria.gonzalez1@org3.com	0903000002	IT	HCM	Backend Developer	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Enterprise Corp
23	3	Matthew	Wilson	matthew.wilson1@org3.com	0903000003	Finance	Hanoi	Financial Analyst	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Enterprise Corp
24	3	Chloe	Moore	chloe.moore1@org3.com	0903000004	HR	Danang	Recruiter	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Enterprise Corp
25	3	Jackson	Taylor	jackson.taylor1@org3.com	0903000005	Operations	HCM	Operations Manager	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Enterprise Corp
26	3	Layla	Anderson	layla.anderson1@org3.com	0903000006	Support	Hanoi	Tech Support	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Enterprise Corp
27	3	Sebastian	Thomas	sebastian.thomas1@org3.com	0903000007	IT	HCM	DevOps Engineer	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Enterprise Corp
28	3	Evelyn	Jackson	evelyn.jackson1@org3.com	0903000008	Marketing	Danang	Content Creator	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Enterprise Corp
29	3	Aiden	White	aiden.white1@org3.com	0903000009	IT	Hanoi	Cloud Engineer	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Enterprise Corp
30	3	Hannah	Harris	hannah.harris1@org3.com	0903000010	Sales	HCM	Sales Manager	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Enterprise Corp
31	4	Samuel	Martin	samuel.martin1@org4.com	0904000001	Sales	HCM	Sales Rep	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Small Business LLC
32	4	Scarlett	Thompson	scarlett.thompson1@org4.com	0904000002	Marketing	Hanoi	Marketing Staff	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Small Business LLC
33	4	David	Young	david.young1@org4.com	0904000003	Support	HCM	Support Agent	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Small Business LLC
34	4	Aria	King	aria.king1@org4.com	0904000004	HR	Hanoi	HR Assistant	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Small Business LLC
35	4	Joseph	Scott	joseph.scott1@org4.com	0904000005	Finance	Danang	Accountant	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Small Business LLC
36	4	Ella	Green	ella.green1@org4.com	0904000006	Operations	HCM	Operations Staff	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Small Business LLC
37	4	Owen	Baker	owen.baker1@org4.com	0904000007	IT	Hanoi	IT Support	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Small Business LLC
38	4	Luna	Adams	luna.adams1@org4.com	0904000008	Support	HCM	Support Engineer	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Small Business LLC
39	4	Wyatt	Perez	wyatt.perez1@org4.com	0904000009	Marketing	Hanoi	Designer	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Small Business LLC
40	4	Sofia	Carter	sofia.carter1@org4.com	0904000010	Sales	Danang	Sales Staff	ACTIVE	2025-11-25 15:14:13.166725	2025-11-25 15:14:13.166725	Small Business LLC
\.


--
-- TOC entry 3518 (class 0 OID 40974)
-- Dependencies: 219
-- Data for Name: organizations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.organizations (id, name, code, created_at, updated_at, column_config) FROM stdin;
1	Tech Startup Inc	TECH001	2025-11-25 15:11:09.47017	2025-11-25 15:11:09.47017	{"columns": ["first_name", "last_name", "email", "phone", "department", "location", "position"]}
2	Manufacturing Co	MFG001	2025-11-25 15:11:09.47017	2025-11-25 15:11:09.47017	{"columns": ["first_name", "last_name", "department", "location", "position"]}
3	Enterprise Corp	ENT001	2025-11-25 15:11:09.47017	2025-11-25 15:11:09.47017	{"columns": ["first_name", "last_name", "email", "phone", "department", "company", "location", "position"]}
4	Small Business LLC	SMB001	2025-11-25 15:11:09.47017	2025-11-25 15:11:09.47017	{"columns": ["first_name", "last_name", "email", "department"]}
\.


--
-- TOC entry 3529 (class 0 OID 0)
-- Dependencies: 220
-- Name: employees_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.employees_id_seq', 40, true);


--
-- TOC entry 3530 (class 0 OID 0)
-- Dependencies: 218
-- Name: organizations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.organizations_id_seq', 4, true);


--
-- TOC entry 3359 (class 2606 OID 40997)
-- Name: employees employees_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.employees
    ADD CONSTRAINT employees_email_key UNIQUE (email);


--
-- TOC entry 3361 (class 2606 OID 40995)
-- Name: employees employees_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.employees
    ADD CONSTRAINT employees_pkey PRIMARY KEY (id);


--
-- TOC entry 3355 (class 2606 OID 40983)
-- Name: organizations organizations_code_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.organizations
    ADD CONSTRAINT organizations_code_key UNIQUE (code);


--
-- TOC entry 3357 (class 2606 OID 40981)
-- Name: organizations organizations_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.organizations
    ADD CONSTRAINT organizations_pkey PRIMARY KEY (id);


--
-- TOC entry 3362 (class 1259 OID 41005)
-- Name: idx_employees_department; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX idx_employees_department ON public.employees USING btree (department);


--
-- TOC entry 3363 (class 1259 OID 41008)
-- Name: idx_employees_email; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX idx_employees_email ON public.employees USING btree (email);


--
-- TOC entry 3364 (class 1259 OID 41092)
-- Name: idx_employees_email_trgm; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX idx_employees_email_trgm ON public.employees USING gin (email public.gin_trgm_ops);


--
-- TOC entry 3365 (class 1259 OID 41006)
-- Name: idx_employees_location; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX idx_employees_location ON public.employees USING btree (location);


--
-- TOC entry 3366 (class 1259 OID 41009)
-- Name: idx_employees_name; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX idx_employees_name ON public.employees USING btree (last_name, first_name);


--
-- TOC entry 3367 (class 1259 OID 41091)
-- Name: idx_employees_name_trgm; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX idx_employees_name_trgm ON public.employees USING gin (((((first_name)::text || ' '::text) || (last_name)::text)) public.gin_trgm_ops);


--
-- TOC entry 3368 (class 1259 OID 41003)
-- Name: idx_employees_organization; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX idx_employees_organization ON public.employees USING btree (organization_id);


--
-- TOC entry 3369 (class 1259 OID 41007)
-- Name: idx_employees_position; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX idx_employees_position ON public.employees USING btree ("position");


--
-- TOC entry 3370 (class 1259 OID 41004)
-- Name: idx_employees_status; Type: INDEX; Schema: public; Owner: postgres
--

CREATE INDEX idx_employees_status ON public.employees USING btree (status);


--
-- TOC entry 3371 (class 2606 OID 40998)
-- Name: employees employees_organization_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.employees
    ADD CONSTRAINT employees_organization_id_fkey FOREIGN KEY (organization_id) REFERENCES public.organizations(id) ON DELETE CASCADE;


-- Completed on 2025-11-25 16:54:48 +07

--
-- PostgreSQL database dump complete
--

\unrestrict exUxKBbEkcnH1QTaeEAZbwPZn0ocx8r7DO88mYSEKBp17v9WuLJibJ6CbXywQfz


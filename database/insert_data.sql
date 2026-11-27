--
-- PostgreSQL database dump
--

\restrict 9bdH7HXdycze32VxpeOdhbiJ2GpKcGU2JfdoipbI0dhD3nJSg5FIlzPsqdQhKg6

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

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
-- Data for Name: auth_group; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- Data for Name: django_content_type; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.django_content_type (id, app_label, model) VALUES (1, 'admin', 'logentry');
INSERT INTO public.django_content_type (id, app_label, model) VALUES (2, 'auth', 'group');
INSERT INTO public.django_content_type (id, app_label, model) VALUES (3, 'auth', 'permission');
INSERT INTO public.django_content_type (id, app_label, model) VALUES (4, 'auth', 'user');
INSERT INTO public.django_content_type (id, app_label, model) VALUES (5, 'contenttypes', 'contenttype');
INSERT INTO public.django_content_type (id, app_label, model) VALUES (6, 'sessions', 'session');


--
-- Data for Name: auth_permission; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (1, 'Can add log entry', 1, 'add_logentry');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (2, 'Can change log entry', 1, 'change_logentry');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (3, 'Can delete log entry', 1, 'delete_logentry');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (4, 'Can view log entry', 1, 'view_logentry');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (5, 'Can add permission', 3, 'add_permission');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (6, 'Can change permission', 3, 'change_permission');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (7, 'Can delete permission', 3, 'delete_permission');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (8, 'Can view permission', 3, 'view_permission');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (9, 'Can add group', 2, 'add_group');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (10, 'Can change group', 2, 'change_group');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (11, 'Can delete group', 2, 'delete_group');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (12, 'Can view group', 2, 'view_group');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (13, 'Can add user', 4, 'add_user');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (14, 'Can change user', 4, 'change_user');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (15, 'Can delete user', 4, 'delete_user');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (16, 'Can view user', 4, 'view_user');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (17, 'Can add content type', 5, 'add_contenttype');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (18, 'Can change content type', 5, 'change_contenttype');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (19, 'Can delete content type', 5, 'delete_contenttype');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (20, 'Can view content type', 5, 'view_contenttype');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (21, 'Can add session', 6, 'add_session');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (22, 'Can change session', 6, 'change_session');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (23, 'Can delete session', 6, 'delete_session');
INSERT INTO public.auth_permission (id, name, content_type_id, codename) VALUES (24, 'Can view session', 6, 'view_session');


--
-- Data for Name: auth_group_permissions; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- Data for Name: auth_user; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- Data for Name: auth_user_groups; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- Data for Name: auth_user_user_permissions; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- Data for Name: individuals; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.individuals (individualid, lastname, firstname, middleinitial, birthdate, gender, iscrew, ispassenger) VALUES ('IND01', 'Reyes', 'Marco', 'A.', '1990-05-14', 'Male', true, false);
INSERT INTO public.individuals (individualid, lastname, firstname, middleinitial, birthdate, gender, iscrew, ispassenger) VALUES ('IND02', 'Santos', 'Clara', 'B.', '1998-09-22', 'Female', false, true);
INSERT INTO public.individuals (individualid, lastname, firstname, middleinitial, birthdate, gender, iscrew, ispassenger) VALUES ('IND03', 'Cruz', 'Liam', 'C.', '1988-03-10', 'Male', true, true);
INSERT INTO public.individuals (individualid, lastname, firstname, middleinitial, birthdate, gender, iscrew, ispassenger) VALUES ('IND-001', 'Dela Cruz', 'Juan', 'M', '1985-04-12', 'Male', true, false);
INSERT INTO public.individuals (individualid, lastname, firstname, middleinitial, birthdate, gender, iscrew, ispassenger) VALUES ('IND-002', 'Santos', 'Maria', 'C', '1990-08-23', 'Female', true, false);
INSERT INTO public.individuals (individualid, lastname, firstname, middleinitial, birthdate, gender, iscrew, ispassenger) VALUES ('IND-003', 'Reyes', 'Gabriel', 'A', '1994-11-05', 'Male', true, false);
INSERT INTO public.individuals (individualid, lastname, firstname, middleinitial, birthdate, gender, iscrew, ispassenger) VALUES ('IND-004', 'Mendoza', 'Sofia', 'L', '1998-02-14', 'Female', false, true);
INSERT INTO public.individuals (individualid, lastname, firstname, middleinitial, birthdate, gender, iscrew, ispassenger) VALUES ('IND-005', 'Garcia', 'Liam', 'R', '2001-06-30', 'Male', false, true);
INSERT INTO public.individuals (individualid, lastname, firstname, middleinitial, birthdate, gender, iscrew, ispassenger) VALUES ('IND-006', 'Torres', 'Chloe', NULL, '1995-09-19', 'Other', false, true);
INSERT INTO public.individuals (individualid, lastname, firstname, middleinitial, birthdate, gender, iscrew, ispassenger) VALUES ('IND-007', 'Villanueva', 'Rafael', 'D', '1988-12-01', 'Male', true, true);
INSERT INTO public.individuals (individualid, lastname, firstname, middleinitial, birthdate, gender, iscrew, ispassenger) VALUES ('IND-008', 'Bautista', 'Elena', 'S', '2003-03-27', 'Female', false, false);


--
-- Data for Name: passengers; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.passengers (passengerid, frequentflyermiles, membership) VALUES ('IND02', 12500, 'Gold');
INSERT INTO public.passengers (passengerid, frequentflyermiles, membership) VALUES ('IND03', 3200, 'Silver');
INSERT INTO public.passengers (passengerid, frequentflyermiles, membership) VALUES ('IND-004', 15400, 'Gold');
INSERT INTO public.passengers (passengerid, frequentflyermiles, membership) VALUES ('IND-005', 2500, 'Silver');
INSERT INTO public.passengers (passengerid, frequentflyermiles, membership) VALUES ('IND-006', 0, NULL);
INSERT INTO public.passengers (passengerid, frequentflyermiles, membership) VALUES ('IND-007', 42000, 'Platinum');


--
-- Data for Name: bookings; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.bookings (bookingid, passengerid, bookingdatetime) VALUES ('B01', 'IND02', '2026-11-25 10:15:00');
INSERT INTO public.bookings (bookingid, passengerid, bookingdatetime) VALUES ('B02', 'IND03', '2026-11-25 14:40:00');
INSERT INTO public.bookings (bookingid, passengerid, bookingdatetime) VALUES ('BK-1001', 'IND-004', '2026-11-15 10:15:00');
INSERT INTO public.bookings (bookingid, passengerid, bookingdatetime) VALUES ('BK-1002', 'IND-005', '2026-11-18 14:45:00');
INSERT INTO public.bookings (bookingid, passengerid, bookingdatetime) VALUES ('BK-1003', 'IND-006', '2026-11-20 09:30:00');
INSERT INTO public.bookings (bookingid, passengerid, bookingdatetime) VALUES ('BK-1004', 'IND-007', '2026-11-22 18:05:00');


--
-- Data for Name: cities; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.cities (cityid, cityname, country, timezone) VALUES ('MNL', 'Manila', 'Philippines', 'Asia/Manila');
INSERT INTO public.cities (cityid, cityname, country, timezone) VALUES ('CEB', 'Cebu', 'Philippines', 'Asia/Manila');
INSERT INTO public.cities (cityid, cityname, country, timezone) VALUES ('DVO', 'Davao', 'Philippines', 'Asia/Manila');
INSERT INTO public.cities (cityid, cityname, country, timezone) VALUES ('SIN', 'Singapore', 'Singapore', 'Asia/Singapore');
INSERT INTO public.cities (cityid, cityname, country, timezone) VALUES ('NRT', 'Tokyo', 'Japan', 'Asia/Tokyo');


--
-- Data for Name: routes; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.routes (routeid, origincityid, destinationcityid) VALUES ('R01', 'MNL', 'CEB');
INSERT INTO public.routes (routeid, origincityid, destinationcityid) VALUES ('R02', 'CEB', 'DVO');
INSERT INTO public.routes (routeid, origincityid, destinationcityid) VALUES ('R03', 'MNL', 'SIN');
INSERT INTO public.routes (routeid, origincityid, destinationcityid) VALUES ('R04', 'MNL', 'NRT');
INSERT INTO public.routes (routeid, origincityid, destinationcityid) VALUES ('R05', 'CEB', 'MNL');


--
-- Data for Name: flights; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.flights (flightid, flightno, routeid) VALUES ('F01', 'MA 801', 'R01');
INSERT INTO public.flights (flightid, flightno, routeid) VALUES ('F02', 'MA 802', 'R02');
INSERT INTO public.flights (flightid, flightno, routeid) VALUES ('F03', 'MA 901', 'R03');
INSERT INTO public.flights (flightid, flightno, routeid) VALUES ('F04', 'MA 902', 'R04');
INSERT INTO public.flights (flightid, flightno, routeid) VALUES ('F05', 'MA 803', 'R05');


--
-- Data for Name: schedules; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.schedules (scheduleid, flightid, departuredatetime, arrivaldatetime) VALUES ('S01', 'F01', '2026-12-10 08:00:00', '2026-12-10 09:20:00');
INSERT INTO public.schedules (scheduleid, flightid, departuredatetime, arrivaldatetime) VALUES ('S02', 'F02', '2026-12-10 11:00:00', '2026-12-10 12:15:00');
INSERT INTO public.schedules (scheduleid, flightid, departuredatetime, arrivaldatetime) VALUES ('S03', 'F03', '2026-12-11 14:30:00', '2026-12-11 18:10:00');
INSERT INTO public.schedules (scheduleid, flightid, departuredatetime, arrivaldatetime) VALUES ('S04', 'F04', '2026-12-15 07:00:00', '2026-12-15 12:30:00');
INSERT INTO public.schedules (scheduleid, flightid, departuredatetime, arrivaldatetime) VALUES ('S05', 'F05', '2026-12-16 15:00:00', '2026-12-16 16:25:00');


--
-- Data for Name: booked_flights; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.booked_flights (bookingid, scheduleid, fare) VALUES ('B01', 'S01', 2088.00);
INSERT INTO public.booked_flights (bookingid, scheduleid, fare) VALUES ('B01', 'S02', 4276.00);
INSERT INTO public.booked_flights (bookingid, scheduleid, fare) VALUES ('B02', 'S03', 8500.00);
INSERT INTO public.booked_flights (bookingid, scheduleid, fare) VALUES ('BK-1001', 'S01', 2088.00);
INSERT INTO public.booked_flights (bookingid, scheduleid, fare) VALUES ('BK-1001', 'S02', 4276.00);
INSERT INTO public.booked_flights (bookingid, scheduleid, fare) VALUES ('BK-1002', 'S03', 6500.00);
INSERT INTO public.booked_flights (bookingid, scheduleid, fare) VALUES ('BK-1003', 'S04', 14200.00);
INSERT INTO public.booked_flights (bookingid, scheduleid, fare) VALUES ('BK-1004', 'S03', 6800.00);
INSERT INTO public.booked_flights (bookingid, scheduleid, fare) VALUES ('BK-1004', 'S05', 2150.00);


--
-- Data for Name: items; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.items (itemid, itemname, listprice) VALUES ('I01', '20kg Checked Baggage', 1200.00);
INSERT INTO public.items (itemid, itemname, listprice) VALUES ('I02', 'In-Flight Meal', 450.00);
INSERT INTO public.items (itemid, itemname, listprice) VALUES ('I03', 'Travel Insurance', 600.00);
INSERT INTO public.items (itemid, itemname, listprice) VALUES ('I04', 'Priority Boarding', 300.00);
INSERT INTO public.items (itemid, itemname, listprice) VALUES ('I05', 'Extra Legroom Upgrade', 1200.00);


--
-- Data for Name: booking_items; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.booking_items (bookingid, itemid, quantity, unitprice) VALUES ('B01', 'I01', 1, 1200.00);
INSERT INTO public.booking_items (bookingid, itemid, quantity, unitprice) VALUES ('B01', 'I02', 2, 450.00);
INSERT INTO public.booking_items (bookingid, itemid, quantity, unitprice) VALUES ('B02', 'I03', 1, 600.00);
INSERT INTO public.booking_items (bookingid, itemid, quantity, unitprice) VALUES ('BK-1001', 'I01', 1, 1100.00);
INSERT INTO public.booking_items (bookingid, itemid, quantity, unitprice) VALUES ('BK-1001', 'I02', 2, 450.00);
INSERT INTO public.booking_items (bookingid, itemid, quantity, unitprice) VALUES ('BK-1002', 'I03', 1, 600.00);
INSERT INTO public.booking_items (bookingid, itemid, quantity, unitprice) VALUES ('BK-1003', 'I01', 2, 1200.00);
INSERT INTO public.booking_items (bookingid, itemid, quantity, unitprice) VALUES ('BK-1003', 'I05', 1, 1200.00);
INSERT INTO public.booking_items (bookingid, itemid, quantity, unitprice) VALUES ('BK-1004', 'I04', 1, 300.00);


--
-- Data for Name: crews; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.crews (crewid) VALUES ('IND01');
INSERT INTO public.crews (crewid) VALUES ('IND03');
INSERT INTO public.crews (crewid) VALUES ('IND-001');
INSERT INTO public.crews (crewid) VALUES ('IND-002');
INSERT INTO public.crews (crewid) VALUES ('IND-003');
INSERT INTO public.crews (crewid) VALUES ('IND-007');


--
-- Data for Name: crew_assignments; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S01', 'IND01', 'Captain');
INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S01', 'IND03', 'Flight Attendant');
INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S03', 'IND01', 'Captain');
INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S01', 'IND-002', 'Flight Attendant');
INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S01', 'IND-007', 'First Officer');
INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S02', 'IND-001', 'Captain');
INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S02', 'IND-002', 'Flight Attendant');
INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S03', 'IND-002', 'Purser');
INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S04', 'IND-001', 'Captain');
INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S04', 'IND-002', 'Purser');
INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S04', 'IND-007', 'First Officer');
INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S05', 'IND01', 'Captain');
INSERT INTO public.crew_assignments (scheduleid, crewid, role) VALUES ('S05', 'IND03', 'Flight Attendant');


--
-- Data for Name: django_admin_log; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- Data for Name: django_migrations; Type: TABLE DATA; Schema: public; Owner: postgres
--

INSERT INTO public.django_migrations (id, app, name, applied) VALUES (1, 'contenttypes', '0001_initial', '2026-11-25 04:09:45.187633+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (2, 'auth', '0001_initial', '2026-11-25 04:09:45.254497+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (3, 'admin', '0001_initial', '2026-11-25 04:09:45.283587+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (4, 'admin', '0002_logentry_remove_auto_add', '2026-11-25 04:09:45.30267+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (5, 'admin', '0003_logentry_add_action_flag_choices', '2026-11-25 04:09:45.309234+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (6, 'contenttypes', '0002_remove_content_type_name', '2026-11-25 04:09:45.32001+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (7, 'auth', '0002_alter_permission_name_max_length', '2026-11-25 04:09:45.326558+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (8, 'auth', '0003_alter_user_email_max_length', '2026-11-25 04:09:45.334304+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (9, 'auth', '0004_alter_user_username_opts', '2026-11-25 04:09:45.343435+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (10, 'auth', '0005_alter_user_last_login_null', '2026-11-25 04:09:45.351166+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (11, 'auth', '0006_require_contenttypes_0002', '2026-11-25 04:09:45.352167+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (12, 'auth', '0007_alter_validators_add_error_messages', '2026-11-25 04:09:45.359771+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (13, 'auth', '0008_alter_user_username_max_length', '2026-11-25 04:09:45.369497+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (14, 'auth', '0009_alter_user_last_name_max_length', '2026-11-25 04:09:45.377741+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (15, 'auth', '0010_alter_group_name_max_length', '2026-11-25 04:09:45.38536+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (16, 'auth', '0011_update_proxy_permissions', '2026-11-25 04:09:45.391356+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (17, 'auth', '0012_alter_user_first_name_max_length', '2026-11-25 04:09:45.40156+08');
INSERT INTO public.django_migrations (id, app, name, applied) VALUES (18, 'sessions', '0001_initial', '2026-11-25 04:09:45.422826+08');


--
-- Data for Name: django_session; Type: TABLE DATA; Schema: public; Owner: postgres
--



--
-- Name: auth_group_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_group_id_seq', 1, false);


--
-- Name: auth_group_permissions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_group_permissions_id_seq', 1, false);


--
-- Name: auth_permission_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_permission_id_seq', 24, true);


--
-- Name: auth_user_groups_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_user_groups_id_seq', 1, false);


--
-- Name: auth_user_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_user_id_seq', 1, false);


--
-- Name: auth_user_user_permissions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.auth_user_user_permissions_id_seq', 1, false);


--
-- Name: django_admin_log_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.django_admin_log_id_seq', 1, false);


--
-- Name: django_content_type_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.django_content_type_id_seq', 6, true);


--
-- Name: django_migrations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.django_migrations_id_seq', 18, true);


--
-- PostgreSQL database dump complete
--

\unrestrict 9bdH7HXdycze32VxpeOdhbiJ2GpKcGU2JfdoipbI0dhD3nJSg5FIlzPsqdQhKg6


from django.shortcuts import render
from django.db import connection, transaction, IntegrityError
from django.contrib.auth.decorators import user_passes_test


def is_airline_staff(user):
    return user.is_authenticated and user.is_staff


def home(request):
    return render(request, "schedules/home.html")


def schedule_checker(request):
    origin_filter = ""
    dest_filter = ""
    flno_filter = ""

    if request.method == "POST":
        origin_filter = request.POST.get("origin_city", "").strip()
        dest_filter = request.POST.get("dest_city", "").strip()
        flno_filter = request.POST.get("flight_no", "").strip()

        query = """
            SELECT
                s.scheduleid,
                f.flightno,
                orig.cityname AS origin_city,
                dest.cityname AS destination_city,
                s.departuredatetime,
                s.arrivaldatetime,
                (
                    (s.arrivaldatetime AT TIME ZONE dest.timezone) -
                    (s.departuredatetime AT TIME ZONE orig.timezone)
                ) AS flight_duration
            FROM schedules s
            JOIN flights f ON s.flightid = f.flightid
            JOIN routes r ON f.routeid = r.routeid
            JOIN cities orig ON r.origincityid = orig.cityid
            JOIN cities dest ON r.destinationcityid = dest.cityid
            WHERE orig.cityname ILIKE %s
              AND dest.cityname ILIKE %s
              AND f.flightno ILIKE %s
            ORDER BY s.departuredatetime ASC;
        """
        params = [f"%{origin_filter}%", f"%{dest_filter}%", f"%{flno_filter}%"]
    else:
        query = """
            SELECT
                s.scheduleid,
                f.flightno,
                orig.cityname AS origin_city,
                dest.cityname AS destination_city,
                s.departuredatetime,
                s.arrivaldatetime,
                (
                    (s.arrivaldatetime AT TIME ZONE dest.timezone) -
                    (s.departuredatetime AT TIME ZONE orig.timezone)
                ) AS flight_duration
            FROM schedules s
            JOIN flights f ON s.flightid = f.flightid
            JOIN routes r ON f.routeid = r.routeid
            JOIN cities orig ON r.origincityid = orig.cityid
            JOIN cities dest ON r.destinationcityid = dest.cityid
            ORDER BY s.departuredatetime ASC;
        """
        params = []

    with connection.cursor() as cursor:
        cursor.execute(query, params)
        schedules = cursor.fetchall()

    return render(request, "schedules/schedule_checker.html", {
        "schedules": schedules,
        "origin_filter": origin_filter,
        "dest_filter": dest_filter,
        "flno_filter": flno_filter,
    })


@user_passes_test(is_airline_staff, login_url='/login')
def route_performance_checker(request):
    route_filter = ""
    origin_filter = ""
    dest_filter = ""

    if request.method == "POST":
        route_filter = request.POST.get("route_id", "").strip()
        origin_filter = request.POST.get("origin_city", "").strip()
        dest_filter = request.POST.get("dest_city", "").strip()

        query = """
            SELECT r.routeid,
                    orig.cityname || ' (' || orig.cityid || ')' AS origin,
                    dest.cityname || ' (' || dest.cityid || ')' AS destination,
                    COUNT(bf.bookingid) AS total_passengers_booked,
                    COALESCE(SUM(bf.fare), 0.00) AS total_route_revenue
            FROM routes r
            JOIN cities orig ON r.origincityid = orig.cityid
            JOIN cities dest ON r.destinationcityid = dest.cityid
            LEFT JOIN flights f ON r.routeid = f.routeid
            LEFT JOIN schedules s ON f.flightid = s.flightid
            LEFT JOIN booked_flights bf ON s.scheduleid = bf.scheduleid
            WHERE r.routeid ILIKE %s AND
                    orig.cityname ILIKE %s AND
                    dest.cityname ILIKE %s
            GROUP BY r.routeid, orig.cityname, orig.cityid,
                    dest.cityname, dest.cityid
            ORDER BY total_route_revenue DESC;
        """
        params = [f"%{route_filter}%",
                  f"%{origin_filter}%",
                  f"%{dest_filter}%"
                  ]
    else:
        query = """
            SELECT r.routeid,
                    orig.cityname || ' (' || orig.cityid || ')' AS origin,
                    dest.cityname || ' (' || dest.cityid || ')' AS destination,
                    COUNT(bf.bookingid) AS total_passengers_booked,
                    COALESCE(SUM(bf.fare), 0.00) AS total_route_revenue
            FROM routes r
            JOIN cities orig ON r.origincityid = orig.cityid
            JOIN cities dest ON r.destinationcityid = dest.cityid
            LEFT JOIN flights f ON r.routeid = f.routeid
            LEFT JOIN schedules s ON f.flightid = s.flightid
            LEFT JOIN booked_flights bf ON s.scheduleid = bf.scheduleid
            GROUP BY r.routeid, orig.cityname, orig.cityid, dest.cityname,
                    dest.cityid
            ORDER BY total_route_revenue DESC;
        """
        params = []

    with connection.cursor() as cursor:
        cursor.execute(query, params)
        routes = cursor.fetchall()

    return render(request, "schedules/route_performance_checker.html", {
        "routes": routes,
        "route_filter": route_filter,
        "origin_filter": origin_filter,
        "dest_filter": dest_filter,
    })


def booking_summary(request):
    booking_filter = ""
    passenger_filter = ""

    if request.method == "POST":
        booking_filter = request.POST.get("booking_id", "").strip()
        passenger_filter = request.POST.get("passenger_name", "").strip()

        query = """
            SELECT
                b.bookingid,
                b.bookingdatetime,
                p.passengerid,
                i.lastname || ', ' || i.firstname AS passenger_name,
                p.membership,
                COALESCE(flight_totals.total_fare, 0.00) AS total_flight_fare,
                COALESCE(item_totals.total_items, 0.00) AS total_item_cost,
                (
                    COALESCE(flight_totals.total_fare, 0.00) +
                    COALESCE(item_totals.total_items, 0.00)
                ) AS total_booking_cost
            FROM bookings b
            JOIN passengers p ON b.passengerid = p.passengerid
            JOIN individuals i ON p.passengerid = i.individualid
            LEFT JOIN (
                SELECT bookingid, SUM(fare) AS total_fare
                FROM booked_flights
                GROUP BY bookingid
            ) flight_totals ON b.bookingid = flight_totals.bookingid
            LEFT JOIN (
                SELECT bookingid, SUM(quantity * unitprice) AS total_items
                FROM booking_items
                GROUP BY bookingid
            ) item_totals ON b.bookingid = item_totals.bookingid
            WHERE b.bookingid ILIKE %s
              AND (i.lastname || ', ' || i.firstname) ILIKE %s
            ORDER BY b.bookingid;
        """
        params = [f"%{booking_filter}%", f"%{passenger_filter}%"]
    else:
        query = """
            SELECT
                b.bookingid,
                b.bookingdatetime,
                p.passengerid,
                i.lastname || ', ' || i.firstname AS passenger_name,
                p.membership,
                COALESCE(flight_totals.total_fare, 0.00) AS total_flight_fare,
                COALESCE(item_totals.total_items, 0.00) AS total_item_cost,
                (
                    COALESCE(flight_totals.total_fare, 0.00) +
                    COALESCE(item_totals.total_items, 0.00)
                ) AS total_booking_cost
            FROM bookings b
            JOIN passengers p ON b.passengerid = p.passengerid
            JOIN individuals i ON p.passengerid = i.individualid
            LEFT JOIN (
                SELECT bookingid, SUM(fare) AS total_fare
                FROM booked_flights
                GROUP BY bookingid
            ) flight_totals ON b.bookingid = flight_totals.bookingid
            LEFT JOIN (
                SELECT bookingid, SUM(quantity * unitprice) AS total_items
                FROM booking_items
                GROUP BY bookingid
            ) item_totals ON b.bookingid = item_totals.bookingid
            ORDER BY b.bookingid;
        """
        params = []

    with connection.cursor() as cursor:
        cursor.execute(query, params)
        bookings = cursor.fetchall()

    return render(request, "schedules/booking_summary.html", {
        "bookings": bookings,
        "booking_filter": booking_filter,
        "passenger_filter": passenger_filter,
    })


def book_flight(request):
    success_msg = ""
    error_msg = ""

    with connection.cursor() as cursor:
        if request.method == "POST":
            booking_id = request.POST.get("booking_id", "").strip()
            passenger_id = request.POST.get("passenger_id", "").strip()
            schedule_id = request.POST.get("schedule_id", "").strip()
            fare = request.POST.get("fare", "").strip()

            try:
                fare_val = float(fare)
                if fare_val < 0:
                    raise ValueError("Fare cannot be negative.")

                with transaction.atomic():
                    cursor.execute(
                        """
                        INSERT INTO bookings (bookingid, passengerid)
                        VALUES (%s, %s);
                        """,
                        [booking_id, passenger_id],
                    )
                    cursor.execute(
                        """
                        INSERT INTO
                            booked_flights (bookingid, scheduleid, fare)
                        VALUES (%s, %s, %s);
                        """,
                        [booking_id, schedule_id, fare_val],
                    )
                success_msg = (
                    f"Successfully booked flight! Booking ID: {booking_id}"
                )
            except IntegrityError:
                error_msg = (
                    f"Booking ID '{booking_id}' already exists or the "
                    "selected passenger/schedule is invalid."
                )
            except ValueError:
                error_msg = "Please enter a valid fare amount (0 or higher)."

        cursor.execute("""
            SELECT
                COALESCE(MAX(CAST(SUBSTRING(bookingid FROM 4) AS INTEGER)),
                1000) + 1
            FROM bookings
            WHERE bookingid ~ '^BK-[0-9]+$';
        """)
        next_num = cursor.fetchone()[0]
        suggested_booking_id = f"BK-{next_num}"

        cursor.execute("""
            SELECT
                p.passengerid,
                i.firstname,
                i.lastname,
                COALESCE(p.membership, 'Standard')
            FROM passengers p
            JOIN individuals i ON p.passengerid = i.individualid
            ORDER BY i.lastname, i.firstname;
        """)
        passengers = cursor.fetchall()

        cursor.execute("""
            SELECT
                s.scheduleid,
                f.flightno,
                c1.cityname,
                c2.cityname,
                s.departuredatetime
            FROM schedules s
            JOIN flights f ON s.flightid = f.flightid
            JOIN routes r ON f.routeid = r.routeid
            JOIN cities c1 ON r.origincityid = c1.cityid
            JOIN cities c2 ON r.destinationcityid = c2.cityid
            ORDER BY s.departuredatetime;
        """)
        schedules = cursor.fetchall()

        cursor.execute("""
            SELECT b.bookingid,
                i.firstname || ' ' || i.lastname AS passenger_name,
                f.flightno, c1.cityid || ' → ' || c2.cityid AS route,
                s.departuredatetime, bf.fare, b.bookingdatetime
            FROM bookings b
            JOIN passengers p ON b.passengerid = p.passengerid
            JOIN individuals i ON p.passengerid = i.individualid
            JOIN booked_flights bf ON b.bookingid = bf.bookingid
            JOIN schedules s ON bf.scheduleid = s.scheduleid
            JOIN flights f ON s.flightid = f.flightid
            JOIN routes r ON f.routeid = r.routeid
            JOIN cities c1 ON r.origincityid = c1.cityid
            JOIN cities c2 ON r.destinationcityid = c2.cityid
            ORDER BY b.bookingdatetime DESC;
        """)
        recent_bookings = cursor.fetchall()

    return render(request, "schedules/book_flight.html", {
        "suggested_booking_id": suggested_booking_id,
        "passengers": passengers,
        "schedules": schedules,
        "recent_bookings": recent_bookings,
        "success_msg": success_msg,
        "error_msg": error_msg,
    })


def add_passenger(request):
    success_msg = ""
    error_msg = ""

    with connection.cursor() as cursor:
        if request.method == "POST":
            individual_id = request.POST.get("individual_id", "").strip()
            last_name = request.POST.get("last_name", "").strip()
            first_name = request.POST.get("first_name", "").strip()
            middle_initial = (
                request.POST.get("middle_initial", "").strip() or None
            )
            birth_date = request.POST.get("birth_date", "").strip()
            gender = request.POST.get("gender", "").strip() or None
            miles = request.POST.get("frequent_flyer_miles", "0").strip()
            membership = request.POST.get("membership", "").strip() or None

            try:
                miles_val = int(miles)
                if miles_val < 0:
                    raise ValueError("Frequent flyer miles "
                                     "cannot be negative.")

                with transaction.atomic():
                    cursor.execute(
                        """
                        INSERT INTO
                            individuals (individualid,
                                        lastname,
                                        firstname,
                                        middleinitial,
                                        birthdate,
                                        gender,
                                        iscrew,
                                        ispassenger)
                        VALUES (%s, %s, %s, %s, %s, %s, false, true);
                        """,
                        [individual_id, last_name, first_name,
                         middle_initial, birth_date, gender],
                    )
                    cursor.execute(
                        """
                        INSERT INTO
                            passengers (passengerid,
                                        frequentflyermiles,
                                        membership)
                        VALUES (%s, %s, %s);
                        """,
                        [individual_id, miles_val, membership],
                    )
                success_msg = (
                    f"Successfully registered passenger {first_name} "
                    "{last_name} ({individual_id})!"
                )
            except IntegrityError:
                error_msg = (
                    f"Passenger ID '{individual_id}' is already registered. "
                    "Please use a different ID."
                )
            except ValueError:
                error_msg = (
                    "Please enter valid passenger details and "
                    "ensure miles are 0 or higher."
                )

        cursor.execute("""
            SELECT
                COALESCE(MAX(CAST(SUBSTRING(individualid FROM 5) AS INTEGER)),
                0) + 1
            FROM individuals
            WHERE individualid ~ '^IND-[0-9]+$';
        """)
        next_num = cursor.fetchone()[0]
        suggested_id = f"IND-{next_num:03d}"

        cursor.execute("""
            SELECT p.passengerid,
                i.lastname,
                i.firstname,
                COALESCE(i.middleinitial, ''),
                i.birthdate,
                COALESCE(i.gender, 'N/A'),
                p.frequentflyermiles,
                COALESCE(p.membership, 'None')
            FROM passengers p
            JOIN individuals i ON p.passengerid = i.individualid
            ORDER BY p.passengerid;
        """)
        passengers = cursor.fetchall()

    return render(request, "schedules/add_passenger.html", {
        "suggested_id": suggested_id,
        "passengers": passengers,
        "success_msg": success_msg,
        "error_msg": error_msg,
    })


@user_passes_test(is_airline_staff, login_url='/login')
def add_schedule(request):
    success_msg = ""
    error_msg = ""

    with connection.cursor() as cursor:
        if request.method == "POST":
            schedule_id = request.POST.get("schedule_id", "").strip()
            flight_id = request.POST.get("flight_id", "").strip()
            dep_strip = request.POST.get("departure_datetime", "").strip()
            departure_dt = dep_strip.replace("T", " ")
            arr_strip = request.POST.get("arrival_datetime", "").strip()
            arrival_dt = arr_strip.replace("T", " ")

            try:
                if arrival_dt <= departure_dt:
                    raise ValueError("Arrival date and time must be "
                                     "later than departure date and time.")

                with transaction.atomic():
                    cursor.execute(
                        """
                        INSERT INTO
                            schedules (scheduleid,
                                        flightid,
                                        departuredatetime,
                                        arrivaldatetime)
                        VALUES (%s, %s, %s, %s);
                        """,
                        [schedule_id, flight_id, departure_dt, arrival_dt],
                    )
                success_msg = f"Successfully added schedule {schedule_id}!"
            except IntegrityError:
                error_msg = (
                    f"Schedule ID '{schedule_id}' already exists "
                    "or the selected flight is invalid."
                )
            except ValueError as e:
                error_msg = str(e)

        cursor.execute("""
            SELECT
                COALESCE(MAX(CAST(SUBSTRING(scheduleid FROM 2) AS INTEGER)),
                0) + 1
            FROM schedules
            WHERE scheduleid ~ '^S[0-9]+$';
        """)
        next_num = cursor.fetchone()[0]
        suggested_schedule_id = f"S{next_num:02d}"

        cursor.execute("""
            SELECT f.flightid, f.flightno, c1.cityname, c2.cityname
            FROM flights f
            JOIN routes r ON f.routeid = r.routeid
            JOIN cities c1 ON r.origincityid = c1.cityid
            JOIN cities c2 ON r.destinationcityid = c2.cityid
            ORDER BY f.flightno;
        """)
        flights = cursor.fetchall()

        cursor.execute("""
            SELECT s.scheduleid, f.flightno, c1.cityname, c2.cityname,
                   s.departuredatetime, s.arrivaldatetime
            FROM schedules s
            JOIN flights f ON s.flightid = f.flightid
            JOIN routes r ON f.routeid = r.routeid
            JOIN cities c1 ON r.origincityid = c1.cityid
            JOIN cities c2 ON r.destinationcityid = c2.cityid
            ORDER BY s.departuredatetime;
        """)
        schedules = cursor.fetchall()

    return render(request, "schedules/add_schedule.html", {
        "suggested_schedule_id": suggested_schedule_id,
        "flights": flights,
        "schedules": schedules,
        "success_msg": success_msg,
        "error_msg": error_msg,
    })

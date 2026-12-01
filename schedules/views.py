from django.shortcuts import render
from django.db import connection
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
            GROUP BY r.routeid, orig.cityname, orig.cityid, dest.cityname, dest.cityid
            ORDER BY total_route_revenue DESC;
        """
        params = [f"%{route_filter}%", f"%{origin_filter}%", f"%{dest_filter}%"]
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
            GROUP BY r.routeid, orig.cityname, orig.cityid, dest.cityname, dest.cityid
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
from django.shortcuts import render
from django.db import connection

def schedule_checker(request):
    origin_filter=""
    dest_filter=""
    flno_filter=""

    if request.method=="POST":
        origin_filter=request.POST.get("origin_city","").strip()
        dest_filter=request.POST.get("dest_city","").strip()
        flno_filter=request.POST.get("flight_no","").strip()

        query="""
            SELECT s.scheduleid,f.flightno,c1.cityname,c2.cityname,
                   s.departuredatetime,s.arrivaldatetime
            FROM schedules s
            JOIN flights f ON s.flightid=f.flightid
            JOIN routes r ON f.routeid=r.routeid
            JOIN cities c1 ON r.origincityid=c1.cityid
            JOIN cities c2 ON r.destinationcityid=c2.cityid
            WHERE c1.cityname ILIKE %s AND c2.cityname ILIKE %s AND f.flightno ILIKE %s
            ORDER BY s.departuredatetime;
        """
        params=[f"%{origin_filter}%", f"%{dest_filter}%", f"%{flno_filter}%"]
    else:
        query="""
            SELECT s.scheduleid,f.flightno,c1.cityname,c2.cityname,
                   s.departuredatetime,s.arrivaldatetime
            FROM schedules s
            JOIN flights f ON s.flightid=f.flightid
            JOIN routes r ON f.routeid=r.routeid
            JOIN cities c1 ON r.origincityid=c1.cityid
            JOIN cities c2 ON r.destinationcityid=c2.cityid
            ORDER BY s.departuredatetime;
        """
        params=[]

    with connection.cursor() as cursor:
        cursor.execute(query,params)
        schedules=cursor.fetchall()

    return render(request,"schedules/schedule_checker.html",{
        "schedules":schedules,
        "origin_filter":origin_filter,
        "dest_filter":dest_filter,
        "flno_filter":flno_filter,
    })
# 
def route_performance_checker(request):
    route_filter=""
    origin_filter=""
    dest_filter=""

    if request.method=="POST":
        route_filter=request.POST.get("route_id","").strip()
        origin_filter=request.POST.get("origin_city","").strip()
        dest_filter=request.POST.get("dest_city","").strip()

        query="""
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
        params=[f"%{route_filter}%", f"%{origin_filter}%", f"%{dest_filter}%"]
    else:
        query="""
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
        params=[]

    with connection.cursor() as cursor:
        cursor.execute(query,params)
        routes=cursor.fetchall()

    return render(request,"schedules/route_performance_checker.html",{
        "routes":routes,
        "route_filter":route_filter,
        "origin_filter":origin_filter,
        "dest_filter":dest_filter,
    })
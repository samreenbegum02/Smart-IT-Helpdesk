import json

tickets = [
    {"ticket_id":101,"employee":"Rahul","department":"HR","category":"Hardware","priority":"High","status":"Closed","resolution_hours":6,"sla_hours":8},
    {"ticket_id":102,"employee":"Priya","department":"Finance","category":"Software","priority":"Medium","status":"Closed","resolution_hours":30,"sla_hours":24},
    {"ticket_id":103,"employee":"Amit","department":"IT","category":"Access","priority":"High","status":"Open","resolution_hours":None,"sla_hours":4},
    {"ticket_id":104,"employee":"Neha","department":"Sales","category":"Network","priority":"Critical","status":"Closed","resolution_hours":5,"sla_hours":4},
    {"ticket_id":105,"employee":"Rohan","department":"HR","category":"Software","priority":"Low","status":"Closed","resolution_hours":20,"sla_hours":48},
    {"ticket_id":106,"employee":"Anjali","department":"Finance","category":"Hardware","priority":"Medium","status":"Closed","resolution_hours":12,"sla_hours":24},
    {"ticket_id":107,"employee":"Arjun","department":"Sales","category":"Access","priority":"High","status":"Closed","resolution_hours":3,"sla_hours":4},
    {"ticket_id":108,"employee":"Meera","department":"IT","category":"Network","priority":"Medium","status":"Open","resolution_hours":None,"sla_hours":8},
    {"ticket_id":109,"employee":"Kabir","department":"Finance","category":"Access","priority":"Critical","status":"Closed","resolution_hours":10,"sla_hours":8},
    {"ticket_id":110,"employee":"Isha","department":"HR","category":"Network","priority":"Low","status":"Closed","resolution_hours":40,"sla_hours":48},
    {"ticket_id":111,"employee":"Dev","department":"IT","category":"Hardware","priority":"High","status":"Closed","resolution_hours":9,"sla_hours":8},
    {"ticket_id":112,"employee":"Sara","department":"Sales","category":"Software","priority":"Medium","status":"Closed","resolution_hours":18,"sla_hours":24},
    {"ticket_id":113,"employee":"Nikhil","department":"Finance","category":"Network","priority":"High","status":"Open","resolution_hours":None,"sla_hours":12},
    {"ticket_id":114,"employee":"Pooja","department":"HR","category":"Access","priority":"Medium","status":"Closed","resolution_hours":7,"sla_hours":8},
    {"ticket_id":115,"employee":"Vikram","department":"IT","category":"Software","priority":"Critical","status":"Closed","resolution_hours":2,"sla_hours":4},
    {"ticket_id":116,"employee":"Tara","department":"Sales","category":"Hardware","priority":"Low","status":"Open","resolution_hours":None,"sla_hours":24}
]

total = len(tickets)

open_count = sum(1 for t in tickets if t["status"] == "Open")
closed_count = sum(1 for t in tickets if t["status"] == "Closed")

closed_hours = [t["resolution_hours"] for t in tickets if t["resolution_hours"] is not None]
avg_resolution = sum(closed_hours) / len(closed_hours)

breaches = [
    t["ticket_id"]
    for t in tickets
    if t["status"] == "Closed"
    and t["resolution_hours"] > t["sla_hours"]
]

print("Total Tickets:", total)
print("Open Tickets:", open_count)
print("Closed Tickets:", closed_count)
print("Average Resolution:", round(avg_resolution, 2))
print("SLA Breaches:", breaches)

def count_by_status(status):
    return sum(1 for t in tickets if t["status"] == status)

def get_sla_breaches():
    return breaches

def department_summary():
    summary = {}
    for t in tickets:
        dept = t["department"]
        summary[dept] = summary.get(dept, 0) + 1
    return summary

report = {
    "total_tickets": total,
    "open_tickets": open_count,
    "closed_tickets": closed_count,
    "sla_breaches": len(breaches),
    "average_resolution_hours": round(avg_resolution, 2)
}

print(json.dumps(report, indent=4))
"""Calculator, checklist and PAGASA lookup tools."""

GO_BAG = ["water", "food", "flashlight", "radio", "batteries", "first aid kit", "medicines",
          "documents", "cash", "clothes", "whistle", "power bank"]


def emergency_supplies(people, days):
    return {"water_liters": people * days * 4, "meals": people * days * 3,
            "assumption": "About 4 L water and 3 meals per person per day; more for heat, illness or pregnancy."}


def check_go_bag(items):
    text = " ".join(items).lower()
    missing = [i for i in GO_BAG if i not in text]
    return {"missing": missing, "covered": len(GO_BAG) - len(missing), "total": len(GO_BAG),
            "note": "Simple word match against a basic checklist."}


def storm_signal(wind_kph):
    for low, number, hours in [(185, 5, 12), (118, 4, 12), (89, 3, 18), (62, 2, 24), (39, 1, 36)]:
        if wind_kph >= low:
            return {"signal": number,
                    "lead_time": f"within {hours} hours of when the signal was first raised, so possibly sooner",
                    "source": "PAGASA TCWS",
                    "note": "Follow official bulletins."}
    return {"signal": None, "note": "Below the 39 km/h threshold. Rain and flooding can still be dangerous."}

def rainfall_warning(mm_per_hour):
    if mm_per_hour > 30:
        level, advice = "Red", "Serious flooding expected in flood-prone areas; follow evacuation orders."
    elif mm_per_hour >= 15:
        level, advice = "Orange", "Flooding is threatening; be ready to evacuate."
    elif mm_per_hour >= 7.5:
        level, advice = "Yellow", "Flooding is possible in low-lying areas; monitor updates."
    else:
        level, advice = None, "Below the yellow threshold; keep monitoring."
    return {"level": level, "advice": advice, "source": "PAGASA rainfall warning levels"}

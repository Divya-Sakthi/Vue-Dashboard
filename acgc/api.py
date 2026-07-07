

import frappe
from frappe.utils import nowdate, getdate
from frappe.utils.data import flt

@frappe.whitelist()
def get_dashboard_data(month=None, year=None, site=None):

    today = getdate(nowdate())

    month = int(month) if month else today.month
    year = int(year) if year else today.year

    filters = {}

    if site:
        filters["site"] = site

    docs = frappe.get_all(
        "Monthly Progress Data",
        filters=filters,
        fields=["name", "posting_date"],
        order_by="posting_date desc"
    )

    doc_name = None

    for d in docs:
        if d.posting_date:
            dt = getdate(d.posting_date)

            if dt.month == month and dt.year == year:
                doc_name = d.name
                break

    if not doc_name:
        return {
            "kpi": [],
            "resident_satisfaction": []
        }

    doc = frappe.get_doc("Monthly Progress Data", doc_name)

    # KPI DATA
    kpi_data = []

    for row in doc.kpi_title:
        kpi_data.append({
             "kpi_title": row.kpi_title,
                "performance_measure": row.performance_measure,
                "achieved": row.achieved
        })

    # Resident Satisfaction
    resident_data = []

    for row in doc.resident_satisfaction_survey:
        resident_data.append({
            "name": row.attribute,
            "data": [
                flt(row.week_1),
                flt(row.week_2),
                flt(row.week_3),
                flt(row.week_4)
            ]
        })
    # Customer Satisfaction Survey

    customer_satisfaction = []

    for row in doc.customer_satisfaction_survey:

        customer_satisfaction.append({
            "resident_name": row.resident_name,
            "room_no": row.room_number,

            "ratings": {

                "employees_responsiveness":
                    row.employees_responsiveness,

                "front_desk_employee":
                    row.rate_desk_employee,

                "room_service_employee":
                    row.room_service_employees,

                "employees_professionalism":
                    row.employees_professionalism,

                "service_quality":
                    row.service_quality,

                "room_cleanliness":
                    row.cleanliness_of_the_room,

                "technical_service_quality":
                    row.technical_service_quality,

                "food_taste":
                    row.taste_of_the_food,

                "restaurant_service":
                    row.service,

                "food_quality":
                    row.food_quality,

                "restaurant_employee_quality":
                    row.restaurant_employees_service_quality,

                "laundry_service_quality":
                    row.laundry_service_quality
            }
        })
    # Meals Summary

    meals_data = [
        {
            "meal": "Breakfast",
            "count": flt(doc.breakfast)
        },
        {
            "meal": "Lunch",
            "count": flt(doc.lunch)
        },
        {
            "meal": "Dinner",
            "count": flt(doc.dinner)
        }
    ]

    laundry_data = [
        {
            "data": flt(doc.laundry)
        }
    ]
    catering_laundry_data = []

    for row in doc.catering_and_laundry_services:
        catering_laundry_data.append({
            "name": row.attribute,
            "data": [
                flt(row.week_1),
                flt(row.week_2),
                flt(row.week_3),
                flt(row.week_4)
            ]
        })
    training_on_data = []

    for row in doc.training_on:
        training_on_data.append({
            "topic": row.training_on,
            "planned": flt(row.planned),
            "conducted": flt(row.conducted),
            "achieved": flt(row.achieved_)
        })
    total_activities_data = []

    for row in doc.total_activities:
        total_activities_data.append({
            "label": row.activity,
            "value": flt(row.total_activities_done)
        })
    # Manpower Summary
    manpower_summary = {
        "functions": [],
        "indicative": [],
        "actual": []
    }

    for row in doc.manpower_summary:
        manpower_summary["functions"].append(row.function)
        manpower_summary["indicative"].append(flt(row.indicative))
        manpower_summary["actual"].append(flt(row.actual))

    manpower_summary_data = [manpower_summary]

    # Manpower Detail
    categories = []
    indicative_series = []
    actual_series = []

    total_indicative = 0
    total_actual = 0

    for row in doc.manpower_detailed:
        categories.append(row.function)
        indicative_series.append(flt(row.indicative))
        actual_series.append(flt(row.actual))

        total_indicative += flt(row.indicative)
        total_actual += flt(row.actual)

    manpower_details_data = [{
        "categories": categories,
        "series": [
            {
                "name": "Indicative",
                "data": indicative_series
            },
            {
                "name": "Actual",
                "data": actual_series
            }
        ],
        "totals": {
            "indicative": total_indicative,
            "actual": total_actual
        }
    }]
    saudi_functions = []
    saudi_total = []
    saudi_nationals = []

    for row in doc.saudisation:
        saudi_functions.append(row.functions)
        saudi_total.append(flt(row.total))
        saudi_nationals.append(flt(row.saudi_nationals))

    manpower_saudi_national_data = [{
        "functions": saudi_functions,
        "total": saudi_total,
        "nationals": saudi_nationals,
        "total_sum": flt(doc.total_manpower),
        "nationals_sum": flt(doc.total_saudi_nationals)
    }]
    # Safety & Environment

    safety_categories = []
    safety_counts = []

    total_count = 0

    for row in doc.safety:
        safety_categories.append(row.injuiry_recorded)
        safety_counts.append(flt(row.count))

        total_count += flt(row.count)

    safety_environment_data = [{
        "categories": safety_categories,
        "counts": safety_counts,
        "totals": {
            "count": total_count
        }
    }]
    # Electricity Consumption

    electricity_categories = []
    electricity_values = []

    for row in doc.energy_management:
        electricity_categories.append(
            getdate(row.date).strftime("%d")
        )
        electricity_values.append(
            flt(row.unit_consumed)
        )

    electricity_data = [{
        "categories": electricity_categories,
        "series": [
            {
                "name": "Units Consumed",
                "data": electricity_values
            }
        ],
        "totals": {
            "electricity": flt(doc.total)
        }
    }]
    # Water Consumption

    water_categories = []
    raw_water_data = []
    sweet_water_data = []

    total_raw = 0
    total_sweet = 0

    for row in doc.water_consumption:

        water_categories.append(
            getdate(row.date).strftime("%d")
        )

        raw_water_data.append(
            flt(row.raw_water)
        )

        sweet_water_data.append(
            flt(row.sweet_water)
        )

        total_raw += flt(row.raw_water)
        total_sweet += flt(row.sweet_water)

    water_consumption_data = [{
        "categories": water_categories,
        "series": [
            {
                "name": "Raw Water",
                "data": raw_water_data
            },
            {
                "name": "Sweet Water",
                "data": sweet_water_data
            }
        ],
        "totals": {
            "raw": total_raw,
            "sweet": total_sweet
        }
    }]
    # Garbage Collection

    garbage_dates = []
    garbage_capacities = []

    total_garbage = 0

    for row in doc.sewage_water_and_garbage:

        if row.date:
            garbage_dates.append(
                getdate(row.date).strftime("%d")
            )

        garbage_capacities.append(
            flt(row.garbage_collection)
        )

        total_garbage += flt(row.garbage_collection)

    garbage_collection_data = [{
        "dates": garbage_dates,
        "capacities": garbage_capacities,
        "totals": total_garbage
    }]
    # Sewage Water Consumption

    sewage_dates = []
    sewage_capacities = []

    total_sewage = 0

    for row in doc.sewage_water_and_garbage:

        if row.date:
            sewage_dates.append(
                getdate(row.date).strftime("%d")
            )

        sewage_capacities.append(
            flt(row.sewage_water)
        )

        total_sewage += flt(row.sewage_water)

    sewage_water_data = [{
        "dates": sewage_dates,
        "capacities": sewage_capacities,
        "totals": total_sewage
    }]
    # Gasoline Consumption

    gasoline_dates = []
    gasoline91_data = []
    diesel_data = []

    total_gasoline91 = 0
    total_diesel = 0

    for row in doc.gasoline_consumption:

        gasoline_dates.append(
            getdate(row.date).strftime("%d")
        )

        gasoline91_data.append(
            flt(row.gasoline_91)
        )

        diesel_data.append(
            flt(row.diesel)
        )

        total_gasoline91 += flt(row.gasoline_91)
        total_diesel += flt(row.diesel)

    gasoline_consumption_data = [{
        "categories": gasoline_dates,
        "series": [
            {
                "name": "Gasoline 91",
                "data": gasoline91_data
            },
            {
                "name": "Diesel",
                "data": diesel_data
            }
        ],
        "totals": {
            "gasoline91": total_gasoline91,
            "diesel": total_diesel
        }
    }]
    # Safety & Environment Checklist

    safety_checklist_categories = []
    safety_checklist_applicable = []
    safety_checklist_actual = []
    safety_checklist_rating = []

    for row in doc.safety_and_environment_checklist:

        safety_checklist_categories.append(
            row.summary_of_scores_and_percentage
        )

        safety_checklist_applicable.append(
            flt(row.applicable)
        )

        safety_checklist_actual.append(
            flt(row.actual)
        )

        safety_checklist_rating.append(
            flt(row.satisfactory_rating)
        )

    safety_environment_checklist_data = [{
        "categories": safety_checklist_categories,
        "applicable": safety_checklist_applicable,
        "actual": safety_checklist_actual,
        "percentage": safety_checklist_rating,

        "totals": {
            "applicable": flt(doc.overall_applicable),
            "actual": flt(doc.overall_actual),
            "percentage": flt(doc.overall_rating)
        }
    }]
    return {
        "kpi": kpi_data,
        "resident_satisfaction": resident_data,
        "customer_satisfaction": customer_satisfaction,
        "meals":meals_data,
        "laundry": laundry_data,
        "catering_laundry_services": catering_laundry_data,
        "training_on": training_on_data,
        "total_activities": total_activities_data,
        "manpower_summary": manpower_summary_data,
        "manpower_details": manpower_details_data,
        "manpower_saudi_national":manpower_saudi_national_data,
        "safety_environment": safety_environment_data,
        "electricity_consumption": electricity_data,
        "water_consumption": water_consumption_data,
        "garbage_collection": garbage_collection_data,
        "sewage_water_consumption": sewage_water_data,
        "gasoline_consumption": gasoline_consumption_data,
        "safety_environment_checklist": safety_environment_checklist_data,
    }
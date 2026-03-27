case_study = {
    "data_quality": [
        {
            "problem": "delivery_time_mins = 0",
            "issue_type": "data entry error",
            "treatment": "replace with null or remove from model training"
        },
        {
            "problem": "order_value_Rs = 295000 bakery order",
            "issue_type": "outlier",
            "treatment": "investigate and cap at upper percentile or exclude"
        },
        {
            "problem": "prep_time_mins < 0",
            "issue_type": "data entry error",
            "treatment": "set to null and impute using group median"
        },
        {
            "problem": "customer_rating nulls and zeros",
            "issue_type": "missing + invalid values",
            "treatment": "convert 0 to null, create missing flag, then impute if needed"
        }
    ],
    "distribution_analysis": {
        "shape": "right-skewed",
        "reason": "mean > median",
        "transformation": "log1p(delivery_time_mins)"
    },
    "correlation_interpretation": {
        "incorrect_logic": "correlation does not imply causation",
        "actual_meaning": "higher delivery time is associated with higher refund rate",
        "possible_confounders": ["rain_flag", "order_category", "prep_time_mins", "hub_id"]
    },
    "bimodal_pattern": {
        "possible_reasons": [
            "rush hour vs non-rush hour",
            "different prep complexity by category",
            "rider allocation differences",
            "hub congestion"
        ],
        "why_it_matters": "model may average two different patterns and predict poorly",
        "modeling_risk": "wrong assumptions about one single distribution"
    },
    "business_tradeoff": {
        "priority": "Precision",
        "reason": "false positives increase rider reallocation cost"
    },
    "feature_engineering": [
        "order_load_intensity = items_count / prep_time_mins",
        "delivery_pressure = rider_distance_km * rain_flag",
        "high_peak_order = 1 if order_hour in [12,13,14,19,20,21] else 0"
    ]
}

print("Day 27 – ZeptoFresh Case Study")

print("\n(a) Data Quality Diagnosis")
for item in case_study["data_quality"]:
    print(item)

print("\n(b) Distribution Analysis")
print(case_study["distribution_analysis"])

print("\n(c) Correlation Interpretation")
print(case_study["correlation_interpretation"])

print("\n(d) Bimodal Pattern")
print(case_study["bimodal_pattern"])

print("\n(e) Business Trade-Off")
print(case_study["business_tradeoff"])

print("\n(f) Feature Engineering")
for feature in case_study["feature_engineering"]:
    print(feature)
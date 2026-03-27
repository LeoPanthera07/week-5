problem_identification = {
    "learning_type": "Supervised Learning",
    "reason_learning_type": "Target variable will_churn_next_30d is available in historical data.",
    "problem_type": "Classification",
    "reason_problem_type": "Target is binary: 1 = Churn, 0 = Active.",
    "curriculum_category": "Supervised Machine Learning -> Binary Classification"
}

ml_pipeline = {
    "Data Collection": [
        "Collect historical pharmacy-level records for 15 months",
        "Use features like last_order_date, order_frequency_60d, avg_order_value, app_sessions_30d",
        "Include financial, engagement, and demographic columns"
    ],
    "Data Preprocessing": [
        "Handle missing values",
        "Encode city_tier and store_type",
        "Create features like days_since_last_order and engagement_drop_flag"
    ],
    "Model Training": [
        "Train a binary classification model on will_churn_next_30d",
        "Use behavioral, financial, engagement, and demographic features"
    ],
    "Model Evaluation": [
        "Check recall, precision, confusion matrix, ROC-AUC or PR-AUC",
        "Focus on not missing important churners"
    ],
    "Deployment": [
        "Deploy as churn-risk scoring system",
        "Generate ranked pharmacy list for retention team outreach"
    ]
}

evaluation_strategy = {
    "priority_metric": "Recall",
    "why": [
        "Business can tolerate extra false positives",
        "Business cannot tolerate losing high-value churners"
    ],
    "tradeoff": "Higher recall will catch more churners but also increase unnecessary outreach."
}

advanced_thinking = {
    "problem": "Tier-3 stores have different ordering patterns from Tier-1 stores.",
    "recommended_approach": "Use one global model with city_tier interaction features first.",
    "interaction_examples": [
        "city_tier x order_frequency_60d",
        "city_tier x avg_order_value",
        "city_tier x app_sessions_30d"
    ],
    "fallback_plan": "If performance by city tier is weak, train separate tier-specific models."
}

print("1. Problem Identification")
for key, value in problem_identification.items():
    print(f"{key}: {value}")

print("\n2. 5-Stage ML Pipeline")
for stage, actions in ml_pipeline.items():
    print(f"\n{stage}:")
    for action in actions:
        print("-", action)

print("\n3. Evaluation Strategy")
for key, value in evaluation_strategy.items():
    print(f"{key}: {value}")

print("\n4. Advanced Thinking")
for key, value in advanced_thinking.items():
    print(f"{key}: {value}")
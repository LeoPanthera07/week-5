# Day 26 – Pharmalink Case Study

## 1. Problem Identification

### Is this Supervised or Unsupervised learning?
This is a **Supervised Learning** problem because the dataset contains a clear target variable: `will_churn_next_30d`.  
The model will learn from historical examples where the input features are known and the output label (churn or active) is also known.

### Is this Classification or Regression?
This is a **Classification** problem because the target variable has two classes:

- `1` → Churn
- `0` → Active

The goal is to predict which class a pharmacy belongs to, not to predict a continuous number.

### Which specific ML category from this week’s curriculum does this belong to?
This belongs to **Supervised Machine Learning → Classification**.  
More specifically, it is a **binary classification churn prediction problem**.

---

## 2. Mapping to the 5-Stage ML Pipeline

### Data Collection
Pharmalink should collect historical pharmacy-level behavior from the last 15 months using columns such as:

- `last_order_date`
- `order_frequency_60d`
- `avg_order_value`
- `app_sessions_30d`
- `credit_utilization_ratio`
- `payment_delay_days`
- `outstanding_amount`
- `product_diversity_score`
- `return_rate`
- `complaints_logged`
- `city_tier`
- `years_of_operation`
- `store_type`
- `will_churn_next_30d`

These features capture ordering, financial, engagement, and demographic signals.

### Data Preprocessing
Pharmalink should:
- Handle missing values in columns like `app_sessions_30d` or `payment_delay_days`
- Convert categorical columns such as `city_tier` and `store_type` into model-friendly format
- Create useful features like:
  - days since last order
  - credit stress flag from `credit_utilization_ratio`
  - engagement drop indicator from `app_sessions_30d`
- Standardize definitions so Tier-1 and Tier-3 behavior can be compared fairly

### Model Training
Pharmalink should train a binary classification model using historical labeled data where the target is `will_churn_next_30d`.  
The model should learn patterns such as low `order_frequency_60d`, high `payment_delay_days`, low `product_diversity_score`, and reduced `app_sessions_30d`.

### Model Evaluation
Pharmalink should evaluate the model using:
- Recall
- Precision
- Confusion Matrix
- ROC-AUC or PR-AUC

This is important because leadership explicitly says that missing a high-value churn case is more costly than making extra unnecessary calls.

### Deployment
Pharmalink should deploy the model as a churn-risk scoring system that runs regularly, such as every week or every day.  
The output should be a ranked list of pharmacies with high churn probability so the retention team can proactively contact them.

---

## 3. Evaluation Strategy

### Should the company prioritize Precision or Recall?
Pharmalink should prioritize **Recall**.

### Why?
The CRO clearly says the company can tolerate contacting 500 pharmacies that would not churn, but losing a high-revenue hospital account is unacceptable.  
That means false positives are acceptable, but false negatives are expensive.

### What business trade-off does this represent?
This is a trade-off between:
- **Higher Recall** → catch more real churners, but contact more pharmacies unnecessarily
- **Higher Precision** → fewer unnecessary calls, but more actual churners may be missed

For Pharmalink, the business prefers missing fewer churners even if it means more extra calls.

---

## 4. Advanced Thinking

### Tier-3 stores behave differently. How should this be handled?
Tier-3 stores place fewer but larger bulk orders, so the same inactivity window may mean something different for them than for Tier-1 pharmacies.  
Because of this, one single rule for all stores may create incorrect churn labels or weak model behavior.

### Best approach
The best first approach is:

**Use one global model, but add interaction features with `city_tier`.**

Examples:
- `city_tier × order_frequency_60d`
- `city_tier × avg_order_value`
- `city_tier × app_sessions_30d`

### Why not only one global model with no adjustment?
A plain global model may treat Tier-3 inactivity as churn too aggressively, even though large rural pharmacies naturally order less frequently.

### Why not directly train separate models first?
Separate models may help, but they reduce data available per segment and increase operational complexity.  
A better practical approach is:

1. Start with one global model  
2. Add `city_tier` and interaction features  
3. Compare performance by tier  
4. If Tier-3 performance is still weak, then train separate models for Tier-1 vs Tier-2/3

### Final recommendation
Start with a **global classification model + city-tier-aware features**, then evaluate recall and precision separately for each tier.  
If Tier-3 churn detection remains weak, move to tier-specific models.

---

## Final Conclusion

Pharmalink’s churn problem is a **supervised binary classification** task.  
The model should be evaluated primarily with **Recall**, because the business cost of missing real churners is much higher than the cost of calling extra pharmacies.  
A city-tier-aware modeling strategy is necessary because Tier-3 stores have different purchasing patterns from Tier-1 stores.
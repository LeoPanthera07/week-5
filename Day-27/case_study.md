# Day 27 – ZeptoFresh Case Study

## (a) Data Quality Diagnosis

### 1. `delivery_time_mins = 0`
- **Issue Type:** Data entry error
- **Why:** A completed delivery cannot realistically take 0 minutes.
- **Specific Treatment:** Mark these 214 rows as invalid delivery-time records and either:
  - replace them with null and impute later if justified, or
  - remove them from model training if delivery time is the target

### 2. `order_value_Rs = 2,95,000` for a bakery order
- **Issue Type:** Outlier
- **Why:** This value is extremely far from the median Rs. 310 and likely does not represent normal customer behavior.
- **Specific Treatment:** Investigate the source row; if confirmed abnormal, cap it using percentile-based winsorization (for example 99th percentile) or exclude it from feature modeling.

### 3. `prep_time_mins < 0`
- **Issue Type:** Data entry error
- **Why:** Negative preparation time is logically impossible.
- **Specific Treatment:** Convert negative prep times to null and impute using median prep time within the same `order_category` and `city`.

### 4. `customer_rating` has nulls and zeros
- **Issue Type:** Missing value + invalid value
- **Why:** Ratings are expected between 1 and 5, so nulls are missing data and zeros are structurally invalid.
- **Specific Treatment:** Convert 0 to null first, then create:
  - `rating_missing_flag`
  - imputed rating using median or category-based fill only if needed for modeling

---

## (b) Distribution Analysis

### What does mean > median indicate?
Since mean delivery time (18.4) is greater than median delivery time (14.2), the distribution is **right-skewed**.  
This means most deliveries happen around lower times, but a small number of very delayed orders pull the mean upward.

### Rough ASCII Histogram

```text
Delivery Time
10-15 min   ############################
15-20 min   ##################
20-25 min   ###########
25-30 min   #######
30-35 min   ####
35-40 min   ##
40+ min     #
```

This shape shows a long tail on the right side.

### Which transformation should be applied?
A **log transformation** such as `log1p(delivery_time_mins)` is a good choice before modeling.  
It reduces the effect of extreme late deliveries, makes the distribution less skewed, and helps many models learn more stable patterns.

---

## (c) Correlation Interpretation

### What is logically incorrect in the product manager’s conclusion?
The incorrect part is assuming that **correlation means causation**.  
A strong positive correlation between `delivery_time_mins` and `refund_issued` does not prove that delay alone causes refunds.

### What does correlation actually indicate?
It indicates that when delivery time increases, refund issuance tends to increase as well.  
It shows association, not direct cause-effect certainty.

### Two possible confounders
Possible confounders include:
- `rain_flag` — rain can increase delays and also increase refund requests
- `order_category` — some categories like fresh food may be more refund-sensitive if delayed
- `prep_time_mins` — long preparation can increase total delay and customer dissatisfaction
- `city` or `hub_id` — some hubs may systematically perform worse on both delivery and refunds

---

## (d) Bimodal Pattern in Tier-1 Cities

### What operational reasons could explain this?
Possible reasons:
- one group of orders is handled during low-traffic periods and gets delivered in 12–14 minutes
- another group happens during rush hours, rain, or hub congestion and gets delivered in 28–32 minutes
- different order categories may have different prep times
- rider allocation or batching rules may create two delivery-speed clusters

### Why must this be addressed before modeling?
Because bimodality means there may be **two different operating regimes** inside the same city.  
If ignored, the model may average the two behaviors and fail to learn the real drivers of delay.

### What modeling mistake might occur if ignored?
The model may assume a single smooth distribution and produce poor predictions.  
This can lead to unstable coefficients, weak thresholds, or biased late-risk predictions for Tier-1 cities.

---

## (e) Business Trade-Off Question

### Should the company prioritize Precision or Recall?
ZeptoFresh should prioritize **Precision**.

### Why?
The business says that aggressively flagging too many orders as late-risk increases operational cost because of unnecessary rider reallocations.  
That means false positives are expensive.

### Business trade-off
- **Higher Precision** → fewer unnecessary interventions, lower operational waste
- **Lower Recall** → some truly late orders may be missed

This means the company prefers a model that is more selective, even if it does not catch every risky order.

---

## (f) Advanced Feature Engineering

### 1. `order_load_intensity = items_count / prep_time_mins`
This estimates how heavy the order load is relative to preparation speed.

### 2. `delivery_pressure = rider_distance_km * rain_flag`
This captures how rain amplifies the effect of travel distance on delays.

### 3. `high_peak_order = 1 if order_hour in [12, 13, 14, 19, 20, 21] else 0`
This identifies lunch and dinner peak windows that may increase delay probability.

### Optional additional ideas
- `value_per_item = order_value_Rs / items_count`
- `prep_to_delivery_ratio = prep_time_mins / delivery_time_mins`
- `engagement_risk = coupon_used * refund_issued`

---

## Final Summary

- The dataset contains clear data quality problems: invalid zeros, negative times, extreme outliers, and missing/invalid ratings.
- Delivery time is right-skewed and should be transformed before modeling.
- Correlation between delay and refund does not prove causation.
- Bimodal delivery time in Tier-1 cities suggests multiple operational patterns.
- For late-risk prediction, the company should prioritize **Precision** because false positives increase operational cost.
- Feature engineering should capture traffic, order complexity, and operational stress.
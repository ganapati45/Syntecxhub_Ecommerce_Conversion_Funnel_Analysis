# E-commerce Conversion Funnel Analysis

**Syntecxhub Data Analysis Internship – Task 3, Project 1**  
**Data status:** Synthetic demonstration dataset created for this project. It is not actual Syntecxhub, retailer, or customer data.

## 1. Objective
Analyze the e-commerce journey from visit → product view → add to cart → purchase, measure drop-off and conversion at each stage, identify potential bottlenecks, and recommend improvements.

## 2. Dataset
- One row represents one synthetic website session.
- Sessions: 15,000
- Date range: 2026-09-01 to 2026-11-29
- Dimensions: traffic source, device, session date, session duration and pages viewed.
- Funnel flags: Visit, Product_View, Add_To_Cart and Purchase.
- Revenue is generated only for sessions with a purchase.

## 3. Method
1. Checked required columns and removed duplicate Session_ID records.
2. Treated each stage as a binary flag and enforced the stage order so a purchase requires an add-to-cart, an add-to-cart requires a product view, and a product view requires a visit.
3. Counted sessions at each funnel stage.
4. Calculated stage conversion as current-stage sessions divided by previous-stage sessions. Overall conversion is purchases divided by visits.
5. Compared purchase conversion across traffic sources and devices.

## 4. Funnel results
| Stage        |   Sessions |   Conversion_From_Previous_Pct |   Drop_Off_From_Previous_Pct |
|:-------------|-----------:|-------------------------------:|-----------------------------:|
| Visit        |      15000 |                         100    |                         0    |
| Product View |      11070 |                          73.8  |                        26.2  |
| Add to Cart  |       3854 |                          34.81 |                        65.19 |
| Purchase     |       1580 |                          41    |                        59    |

Overall visit-to-purchase conversion: **10.53%**.  
Total simulated revenue: **$134,014.57**.

## 5. Traffic source performance
| Traffic_Source   |   Sessions |   Purchases |   Purchase_Conversion_Pct |   Revenue_USD |
|:-----------------|-----------:|------------:|--------------------------:|--------------:|
| Email            |       1471 |         301 |                     20.46 |       25366.2 |
| Organic Search   |       5184 |         391 |                      7.54 |       32595.2 |
| Paid Search      |       3449 |         367 |                     10.64 |       31325.1 |
| Referral         |       2207 |         327 |                     14.82 |       28545.2 |
| Social           |       2689 |         194 |                      7.21 |       16182.8 |

The highest observed source conversion in this synthetic sample is **Email (20.46%)**; the lowest is **Social (7.21%)**. These are generated sample results, not measured company performance.

## 6. Bottleneck and recommendations
The largest percentage loss between adjacent funnel stages in this synthetic dataset occurs at **Add to Cart (65.19% drop-off from the previous stage)**.

Suggested actions to test:
- Improve product page clarity, image quality, price/shipping visibility and page speed.
- Make add-to-cart feedback clear and keep cart contents persistent.
- Simplify checkout, reduce unnecessary form fields and offer clear delivery/payment information.
- Review device- and source-level results to prioritize investigation; run A/B tests before claiming improvements.

## 7. Limitations
The dataset is synthetic. Conversion rates and patterns are illustrative only and must not be presented as actual business findings. The dataset is session-level, not person-level funnel attribution across multiple sessions. A real implementation should validate event definitions, consent, bot filtering, sessionization and attribution windows.

## 8. Deliverables
Python analysis, synthetic CSV, output tables, visualizations and an interactive Streamlit dashboard are included. See README.md for run instructions.

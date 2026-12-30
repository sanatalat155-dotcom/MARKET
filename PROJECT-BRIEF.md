# Basketwise — Market Basket Analysis Prototype

## Project goal

Turn transaction line items into understandable product associations that can inform cross-sell bundles, cart add-ons, and follow-up campaigns. The prototype is based on the internship brief and emphasizes measurable business outcomes such as average order value (AOV), recommendation click-through rate, and add-to-cart rate.

## What is included

- A responsive dashboard with overview metrics, a basket trend illustration, and a sample opportunity spotlight.
- Navigable views for association rules, product-pair activation ideas, campaign planning, shopping-context segments, data flow, and mining settings.
- Example association metrics: support, confidence, lift, leverage, and conviction.
- Search and category filters, plus CSV export of the sample association rules.
- A proposed system design and a 10-day delivery plan below.

**The rules, chart values, transaction counts, and dollar opportunities in the demo are illustrative only.** There is no POS/CRM dataset connected, no trained model, no live API, no cache, and no measured campaign outcome. Replace the demo values with metrics computed from the internship dataset before presenting them as findings.

## Suggested 10-day delivery plan

| Day | Deliverable |
|---|---|
| 1 | Confirm the dataset, business question, product catalog, data permissions, and a simple baseline. Profile transaction counts, item frequencies, missing values, cancellations, and refunds. |
| 2 | Build a repeatable cleaning step. Exclude canceled/refunded orders and agree with the supervisor on treatment of bulk orders, variants, and sparse SKUs. |
| 3 | Create transaction-item baskets or a sparse one-hot representation. Implement Apriori on a representative sample and document support/confidence/lift. |
| 4 | Implement FP-Growth and compare with Apriori using the same cleaned data and thresholds. Record runtime, memory if available, and rule counts. |
| 5 | Implement or demonstrate ECLAT; benchmark all three approaches on fixed subsets. Select an approach based on measured data size and runtime. |
| 6 | Add leverage, conviction, minimum lift, maximum rule length, and margin-aware ranking. Validate rule arithmetic against transaction counts. |
| 7 | Build a small recommendation-serving API (e.g. FastAPI) for top consequents from a basket. Keep Redis and distributed Spark/Airflow as optional extensions unless the environment and data justify them. |
| 8 | Connect the dashboard to the computed rule output. Prepare product-page, cart, and post-purchase campaign examples, with inventory and margin checks. |
| 9 | Define an MBA-vs-popularity experiment; review CTR, add-to-cart rate, AOV, and guardrails. Add a simple weekly rule-degradation check if historical runs exist. |
| 10 | Re-run the analysis, review results with the internship supervisor, fix presentation issues, and submit the code, methodology, limitations, and demo. |

This is a scoped plan, not a claim that the listed backend or experiments are already built. Prioritize a complete, reproducible analysis on the available dataset over enterprise-scale infrastructure if ten days or data access are limited.

## Data shape and preparation

Expected normalized sources:

- `transactions`: `transaction_id`, `customer_id`, `timestamp`, `store_id`, and order status.
- `transaction_items`: `transaction_id`, `product_id`, `quantity`, `price_at_purchase`.
- `products`: `product_id`, `SKU`, `category`, `brand`, and `margin`.

Remove cancellations and refunds, define how bulk orders are handled, map variants to meaningful product groupings where needed, and convert each transaction into a set of products. Do not expose personally identifiable customer data in the analytical dashboard. Capture the cleaning decisions so the results are reproducible.

## Rule measures

For rule `X → Y`, with `X` and `Y` disjoint:

- **Support** = transactions containing `X ∪ Y` / all transactions.
- **Confidence** = support(`X ∪ Y`) / support(`X`).
- **Lift** = confidence / support(`Y`). Lift above 1 indicates positive association; below 1 indicates a negative association and may help identify alternatives, but does not alone prove an upsell opportunity.
- **Leverage** = support(`X ∪ Y`) − support(`X`) × support(`Y`).
- **Conviction** = (1 − support(`Y`)) / (1 − confidence).
- **Profit-weighted lift** (brief's proposed score) = lift × margin(`Y`). Confirm that the margin definition and scale make comparisons meaningful; an experiment is still needed to establish incremental profit.

Choose support in relation to the catalog and transaction volume. Treat the brief's 0.1% support example, lift > 1.2, and length 3–4 as starting hypotheses, then explain and record the final thresholds.

## Proposed architecture

`POS / e-commerce → cleaning and basket preparation → Apriori / FP-Growth / ECLAT benchmark → scored, versioned rules → FastAPI recommendation endpoint → dashboard and customer-facing placements`

Start with a single-machine implementation using the internship dataset. Add a scheduled Airflow workflow, distributed Spark mining, PostgreSQL persistence, or Redis caching only if scale, runtime, and available infrastructure require them. The brief's example endpoint is `GET /api/v1/recommend?product_ids=101,105`; return a small ranked list with rule measures and a model/version timestamp.

## Evaluation and limitations

Compare MBA recommendations with a most-popular-items baseline using a randomized control/variant design where feasible. Monitor recommendation CTR, recommendation-driven add-to-cart rate, AOV, inventory availability, and customer-experience guardrails. Offline support, confidence, lift, or revenue estimates are not causal proof of campaign impact. Consider weekly rule degradation only after multiple comparable refreshes exist.

For a clear internship submission, include dataset provenance and permissions, cleaning choices, algorithm benchmark results, thresholds, selected rules, a few actionable campaign examples, limitations, and a short demo. Treat geographic, demographic, sequential upsell, and graph-based cold-start recommendations as future work unless time and appropriate data are available.

## Run the interface

Open `index.html` in a modern browser. It is a static, dependency-free prototype; a network connection is only needed for the optional Google Fonts. The CSV export contains the illustrative rules currently shown in the interface.

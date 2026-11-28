# Final Project Report

## Abstract

The E-Commerce Business Intelligence Dashboard is a browser-based application
for exploring synthetic order data. It connects Flask to MySQL, uses Pandas and
NumPy to calculate documented sales measures, and uses Matplotlib to render
monthly, category, and region charts. The dashboard supports an inclusive
order-date range and excludes cancelled orders from eligible sales measures.

## Introduction

Managers need a consistent view of revenue and order performance. Individual
order lines contain quantities, prices, discounts, and refunds; without common
rules, summaries can exclude or deduct amounts inconsistently. This project
demonstrates a small end-to-end data application that stores transactions,
calculates KPIs, and presents results in a dashboard.

All seeded data is synthetic. The example dataset spans January through
December 2025 and contains products, orders, and item lines; it includes
completed, delivered, and cancelled orders, discounts, and partial returns.

## Requirements

### Functional

- Persist orders, products, and order-item details in MySQL.
- Calculate eligible gross sales, discounts, refunds, net revenue, eligible
  order count, and average order value.
- Summarize monthly revenue and month-over-month growth.
- Compare sales by product category and region.
- Provide a responsive dashboard, three Matplotlib charts, and read-only APIs.
- Filter dashboard and analytics data inclusively by order date.
- Return safe errors for invalid date inputs and database/chart failures.

### Non-functional and project constraints

- Keep the schema names and fields consistent.
- Keep credentials outside Python source.
- Use synthetic data, server-side templates, and maintainable beginner-level
  components.
- Do not include authentication, payment, cart, or machine-learning systems.

## Methodology

1. Designed `orders`, `products`, and `order_items` with keys, constraints,
   and foreign-key relationships.
2. Seeded synthetic 2025 order transactions.
3. Implemented a reusable database connection helper and joined read query.
4. Validated records and calculated sales summaries with Pandas and NumPy.
5. Rendered those summaries in Flask templates and generated images using
   Matplotlib's Agg backend.
6. Added pytest coverage for analytics, APIs, filters, queries, and chart
   output.

## Implementation

The browser route `/` reads order data and product count, passes the shared
analytics result to Jinja, and displays four KPI cards and summary tables.
Chart images are generated on demand by `/charts/<chart_name>.png` and
streamed from memory; they are not hardcoded or saved as precomputed data.

The API exposes `/health`, product/order/order-item lists, a consolidated
analytics response, and dedicated summary, monthly, category, and regional
routes. `start_date` and `end_date` are validated as `YYYY-MM-DD` and used in
parameterized inclusive SQL conditions.

## Results and verification

The automated pytest suite completed with **34 passed in 1.87 seconds** on
2026-10-19. The tests cover calculations, exclusions, empty inputs, date
validation, parameterized date filters, PNG output, and route behavior. API
route tests use mocks where described in [`testing.md`](testing.md).

The current local MySQL database was queried during documentation preparation:
it contained 8 products, 24 orders, and 48 order-item lines. The live analytics
query returned $3,035.00 gross sales, $163.00 discounts, $211.00 refunds,
$2,661.00 net sales, 22 eligible orders, and $120.95 AOV at that time. These
are a verified snapshot of the local synthetic database, not hardcoded
application outputs; values may change if its records change.

## Limitations

- The demonstration dataset is small and synthetic; it does not represent
  market performance.
- Tax and shipping are absent from the schema and excluded.
- Refund amounts are stored totals; the application does not model refund
  events, policies, or reasons.
- A date filter changes the data loaded for that report. Consequently, the
  first month shown in a filtered report has no earlier month in that same
  result for growth comparison.
- Tests using mocks do not replace testing against a user's own MySQL setup.
- The application is a local educational Flask development app, not a
  production deployment. It has no login, roles, caching, or monitoring.
- Bootstrap CSS is loaded from a CDN; external network access is needed for
  Bootstrap styles.

## Conclusion

The project demonstrates an end-to-end Flask/MySQL reporting workflow with
transparent KPI formulas and a responsive visualization layer. Reusing the
same analysis function for the dashboard and APIs helps maintain consistent
business rules, while parameterized date conditions and explicit empty/error
handling improve reliability.

## Future enhancements

- Add API-level query and result pagination for larger datasets.
- Provide downloadable, privacy-safe report exports.
- Add automated browser tests and a repeatable local MySQL integration-test
  setup.
- Add caching or background report generation if data volume grows.
- Add configurable currency and timezone handling if the schema is extended.
- Consider authentication and production hosting only if the project scope
  later requires them.

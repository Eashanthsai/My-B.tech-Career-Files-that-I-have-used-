# System Design

## Architecture

```mermaid
flowchart LR
    Browser[Browser: Bootstrap dashboard] -->|GET page / APIs / PNGs| Flask[Flask app.py]
    Flask --> DatabaseHelpers[database.py]
    DatabaseHelpers -->|mysql-connector, parameterized SQL| MySQL[(ecommerce_bi_dashboard)]
    Flask --> Analysis[analysis.py: Pandas and NumPy]
    Analysis --> Flask
    Flask --> Charts[charts.py: Matplotlib Agg]
    Charts -->|PNG response from memory| Browser
    Flask -->|Jinja templates| Browser
```

## Components

- **`app.py`:** Flask application factory and routes. It validates date-range
  query parameters, calls the data/analysis functions, renders the dashboard,
  returns JSON APIs, and serves generated chart images.
- **`config.py`:** Reads MySQL connection settings from the project `.env`
  file. Credentials are not stored in Python source.
- **`database.py`:** Opens connections, executes read queries with
  `mysql-connector-python`, and returns rows. The analytics query joins the
  three existing tables; date filters are parameterized.
- **`analysis.py`:** Validates joined rows and produces summary KPIs, monthly
  revenue/growth, category summaries, and regional summaries using Pandas and
  NumPy.
- **`charts.py`:** Creates Matplotlib figures using the noninteractive Agg
  backend and returns PNG bytes through an in-memory stream.
- **`templates/` and `static/css/style.css`:** Render the responsive,
  server-side dashboard and shared error layout. Bootstrap 5 CSS is loaded
  from its CDN.
- **`tests/`:** Unit and Flask test-client coverage. Database/API tests use
  mocks where noted in the test documentation.

## Database design

The schema is created by [`../database/setup_and_seed.sql`](../database/setup_and_seed.sql).

### `orders`

One row per order: `order_id` primary key, `order_status`, `order_date`, and
`region`. Status is one of `completed`, `delivered`, or `cancelled`.

### `products`

One row per catalog product: `product_id` primary key, unique `product_name`,
and `category`.

### `order_items`

One row per product line: `order_item_id` primary key, `order_id` and
`product_id` foreign keys, `quantity`, `unit_price`, line-total
`discount_amount`, `returned_quantity`, and recorded line-total
`refund_amount`.

One order can have multiple item lines; one product can occur on multiple
orders. The pair `(order_id, product_id)` is unique. InnoDB foreign keys prevent
deleting referenced orders or products. The data dictionary contains each
column's types, constraints, and definitions.

## Request and calculation flow

1. A browser requests `/` or an analytics/chart endpoint.
2. Flask validates any `start_date` and `end_date` values as `YYYY-MM-DD` and
   rejects malformed or reversed ranges with HTTP 400.
3. `database.fetch_sales_data()` queries `orders`, `order_items`, and
   `products`. When present, dates are bound as query parameters and filter
   `orders.order_date` inclusively.
4. `analysis.analyze_sales()` computes line gross sales, then subtracts the
   line discount and recorded refund once, excludes cancelled orders, and
   aggregates the eligible rows.
5. The page renders KPI cards and summary tables. Chart routes pass the same
   analytics response data to the Matplotlib chart helper and return PNG
   content from memory.
6. Database/configuration errors return safe HTTP error responses; chart
   generation errors are logged server-side and return an understandable page
   message.

## HTTP route summary

### Browser and health

- `GET /` — dashboard, optional `start_date` and `end_date`.
- `GET /health` — database connectivity response.

### Data APIs

- `GET /api/products`
- `GET /api/orders`
- `GET /api/order-items`

These list routes accept `limit` (1–500) and `offset` (zero or greater).

### Analytics APIs

- `GET /api/analytics`
- `GET /api/analytics/summary`
- `GET /api/analytics/monthly-revenue`
- `GET /api/analytics/category-sales`
- `GET /api/analytics/region-sales`

The analytics routes accept the same optional inclusive date-range parameters
as the dashboard.

### Charts

- `GET /charts/monthly-revenue.png`
- `GET /charts/category-sales.png`
- `GET /charts/region-sales.png`

The optional date filters also apply to chart requests. The chart name is
restricted to the three supported types.

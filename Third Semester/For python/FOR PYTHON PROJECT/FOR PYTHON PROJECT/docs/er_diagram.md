# Entity-relationship diagram

The diagram represents the three-table MySQL schema created by
[`setup_and_seed.sql`](../database/setup_and_seed.sql).

```mermaid
erDiagram
    orders ||--|{ order_items : contains
    products ||--o{ order_items : identifies

    orders {
        INT order_id PK
        ENUM order_status
        DATE order_date
        VARCHAR region
    }

    products {
        INT product_id PK
        VARCHAR product_name UK
        VARCHAR category
    }

    order_items {
        INT order_item_id PK
        INT order_id FK
        INT product_id FK
        SMALLINT quantity
        DECIMAL unit_price
        DECIMAL discount_amount
        SMALLINT returned_quantity
        DECIMAL refund_amount
    }
```

## Relationships

- One order has one or more order-item lines. Each order-item line belongs to
  exactly one order.
- One product can appear in zero or more order-item lines. Each order-item line
  refers to exactly one product.
- The pair `(order_id, product_id)` is unique in `order_items`, so a product
  appears at most once in a particular order.
- `order_items.order_id` references `orders.order_id`;
  `order_items.product_id` references `products.product_id`.

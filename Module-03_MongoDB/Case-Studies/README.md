# Module 3 Case Studies

These are assignment design/reference blueprints. Do not label them as end-to-end executed until datasets, scripts and execution logs are added.

## 1. Dynamic E-Commerce Product Catalog
**Goal:** Store different product categories in a polymorphic `products` collection, using shared fields and nested `attributes`. Create a wildcard index on `attributes.$**`, query nested warranty fields, and aggregate stock valuation by department.

Reference MQL:
```javascript
use EcommerceDB
db.products.createIndex({ "attributes.$**": 1 })
db.products.find({ "attributes.warranty_period_months": { $gte: 12 } })
db.products.aggregate([
  { $group: {
    _id: "$department",
    total_items: { $sum: "$inventory_count" },
    stock_valuation: { $sum: { $multiply: ["$base_price", "$inventory_count"] } },
    average_product_price: { $avg: "$base_price" }
  }},
  { $sort: { stock_valuation: -1 } }
])
```
Amazon Fashion review data is not a complete inventory catalog; preprocess product metadata and supply inventory/department fields before running this exact pipeline.

## 2. IoT Telemetry & Analytics (Bucket Pattern)
**Goal:** Store one bucket per device/time window, append readings atomically, maintain count/min/max and aggregate temperature/vibration.

Assignment reference dataset: https://data.mendeley.com/datasets/23byp7ps2t/1

Reference aggregation:
```javascript
db.sensor_buckets.createIndex({ device_id: 1, start_time: -1 })
db.sensor_buckets.aggregate([
  { $unwind: "$metrics" },
  { $group: {
    _id: "$device_id",
    avg_temp: { $avg: "$metrics.temperature" },
    max_vibration: { $max: "$metrics.vibration" },
    total_readings: { $sum: 1 }
  }}
])
```
The uploaded smart-factory dataset needs field mapping into the expected bucket schema.

## 3. Multi-Document ACID Asset Management
**Goal:** Transfer value between portfolio/asset documents and append an audit ledger record inside one MongoDB transaction. Requires a single-node replica set (`rs0`) or a suitable replica-set/cluster deployment; standalone MongoDB does not support multi-document transactions.

Pseudocode:
1. Connect using PyMongo.
2. Start a client session and transaction.
3. Decrement source balance and increment destination balance.
4. Insert an immutable ledger entry with timestamp and transaction metadata.
5. Commit on success; abort on exception.

**Status:** Design documented; transaction script and replica-set execution not yet validated.

# Data Dictionary

## Source dataset

| Column | Raw data type | Analytical category | Business meaning | Example values | Notes |
|---|---|---:|---|---|---|
| Ship Mode | Text | Categorical | Fulfillment method | Second Class, Standard Class | 4 unique values |
| Segment | Text | Categorical | Customer segment | Consumer, Corporate | 3 unique values |
| Country | Text | Categorical | Customer country | United States | 1 unique value |
| City | Text | Categorical / geographic | Customer city | New York City, Los Angeles | 531 unique values |
| State | Text | Categorical / geographic | Customer state | California, Texas | 49 unique values |
| Postal Code | Integer | Identifier-like numeric / geographic | US ZIP code | 42420, 90036 | Should not be aggregated as a quantity |
| Region | Text | Categorical / geographic | US sales region | West, East, Central, South | 4 unique values |
| Category | Text | Categorical | Broad product class | Furniture, Technology | 3 unique values |
| Sub-Category | Text | Categorical | Detailed product type | Tables, Phones | 17 unique values |
| Sales | Float | Numerical / continuous | Revenue for the record | 261.96, 957.5775 | Minimum 0.444 |
| Quantity | Integer | Numerical / discrete | Units sold | 1 to 14 | 14 unique values |
| Discount | Float | Numerical / continuous | Discount fraction | 0.0 to 0.8 | Decimal fraction, not percentage |
| Profit | Float | Numerical / continuous | Profit contribution | -6599.978 to 8399.976 | 1,871 negative records |

## Data classifications

### Numerical

- Postal Code: geographic identifier stored as integer.
- Sales: continuous monetary value.
- Quantity: discrete unit count.
- Discount: continuous decimal fraction.
- Profit: continuous monetary value.

### Categorical

- Ship Mode
- Segment
- Country
- City
- State
- Region
- Category
- Sub-Category


# Mutual Fund Analytics
# Data Dictionary

## 1. NAV History

| Column | Data Type | Description |
|--------|-----------|-------------|
| amfi_code | INTEGER | Mutual fund code |
| date | DATE | NAV record date |
| nav | FLOAT | Net Asset Value |

## 2. Investor Transactions

| Column | Data Type | Description |
|--------|-----------|-------------|
| transaction_type | TEXT | Type of transaction |
| amount | FLOAT | Transaction amount |
| transaction_date | DATE | Transaction date |
| kyc_status | TEXT | KYC verification status |

## 3. Scheme Performance

| Column | Data Type | Description |
|--------|-----------|-------------|
| expense_ratio | FLOAT | Scheme expense ratio |
| return columns | FLOAT | Scheme returns |

## Database Tables

| Table | Description |
|-------|-------------|
| dim_fund | Fund information |
| dim_date | Date information |
| fact_nav | NAV records |
| fact_transactions | Investor transactions |
| fact_performance | Scheme performance |
| fact_aum | Assets under management |

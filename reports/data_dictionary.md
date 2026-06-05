## 08_investor_transactions.csv

### Cleaning Performed
- Converted `transaction_date` to datetime format.
- Removed duplicate records.
- Validated that all `amount_inr` values are greater than zero.
- Standardized `transaction_type` values (SIP, Lumpsum, Redemption).
- Standardized `kyc_status` values.

### Results
- Verified KYC Records: 30,146
- Pending KYC Records: 2,632
- Final Records After Cleaning: 32,778

### Conclusion
The dataset was found to be largely clean and consistent. All transaction amounts were valid, transaction types were standardized, and KYC statuses were verified for further analytical processing.
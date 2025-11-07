TERADATA_SQL_RULES = """
CRITICAL TERADATA SQL RULES AND DATA REALITY:

1. DATA VOLUMES (MUST KNOW):
   - Consumer_Complaints: 7,080 rows (PRIMARY SOURCE for analysis)
   - Customer_360_Complaints: 5 rows (SAMPLE ONLY - has Customer_ID link)
   - Customer_360_Details: 5 rows (SAMPLE ONLY - customer profiles)

2. DATE FUNCTIONS:
   - Use EXTRACT(YEAR/MONTH/DAY FROM date_column) not DATE_TRUNC
   - Use TD_DAY_OF_WEEK(date) for day of week (returns 1-7)
   - Use ADD_MONTHS(date, n) for date arithmetic
   - Use CURRENT_DATE not GETDATE() or NOW()
   - Format dates: CAST(EXTRACT(YEAR FROM date) AS VARCHAR(4)) || '-' || LPAD(CAST(EXTRACT(MONTH FROM date) AS VARCHAR(2)), 2, '0')

3. LIMITING RESULTS:
   - Use SELECT TOP n not LIMIT n (TOP goes after SELECT)
   - Alternative: Use SAMPLE n for random sampling
   - Use QUALIFY with window functions for row filtering
   - Example: QUALIFY ROW_NUMBER() OVER (PARTITION BY x ORDER BY y) = 1

4. STRING OPERATIONS:
   - Use || for concatenation not CONCAT
   - Use LPAD/RPAD for padding
   - Use LIKE for pattern matching (% wildcard)
   - Use <> not != for not equal
   - UPPER/LOWER for case conversion

5. AGGREGATIONS & NULL HANDLING:
   - Always use NULLIFZERO() to prevent division by zero
   - Use COALESCE(column, default_value) for NULL handling
   - Use CAST(expression AS DECIMAL(p,s)) for percentages
   - Can use column positions (1,2,3) in GROUP BY/ORDER BY
   - HAVING comes after GROUP BY

6. JOINS:
   - Use full table names or proper aliases
   - INNER JOIN syntax: FROM table1 INNER JOIN table2 ON condition
   - Avoid: FROM table1 alias1, table2 alias2 (can cause errors)
   - Be explicit with database.table notation

7. WINDOW FUNCTIONS:
   - Supported: ROW_NUMBER(), RANK(), DENSE_RANK()
   - Use OVER (PARTITION BY x ORDER BY y)
   - Can use with QUALIFY for filtering
   - Example: SUM(COUNT(*)) OVER() for total in percentage calculations

8. CRITICAL COLUMN NAME RULES:
   Customer_360_Details columns WITH SPACES (need quotes):
   - "Customer Identifier", "Customer Type", "Product Holdings"
   - "Total Deposit Balance", "Total Credit Balance", "Total Investments AUM"
   - "Customer Profitability", "Customer Lifetime Value", "Bank Tenure"
   - "Affluence Segment", "Digital Banking Segment", "Branch Banking Segment"
   
   Columns WITHOUT spaces (no quotes):
   - product, issue, complaint_id, Customer_ID, date_received
   - company, state, zip_code, submitted_via

9. PRODUCT NAME MAPPINGS (EXACT STRINGS):
   - Credit reporting: 'Credit reporting, credit repair services, or other personal consumer reports'
   - Credit card: 'Credit card or prepaid card'
   - NOT abbreviated versions

10. COMMON PITFALLS TO AVOID:
    - Don't assume state exists in Customer_360_Complaints (it's in Consumer_Complaints)
    - Don't expect many rows when joining with 5-row tables
    - Don't use LIMIT - use TOP
    - Don't use DATE_TRUNC - use EXTRACT
    - Don't forget quotes on columns with spaces
"""

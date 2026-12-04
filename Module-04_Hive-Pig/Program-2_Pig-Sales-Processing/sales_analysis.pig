sales = LOAD 'input/sales.csv'
USING PigStorage(',')
AS (sale_id:int, product:chararray, amount:int);

filtered_sales = FILTER sales BY amount > 10000;
DUMP filtered_sales;

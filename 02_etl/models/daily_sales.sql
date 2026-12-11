select order_date, sum(revenue) as revenue from {{ source('raw','orders') }} group by order_date

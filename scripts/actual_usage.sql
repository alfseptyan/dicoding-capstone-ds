-- Bind $1 = tenant UUID, $2 = first forecast date. Read only, no customer fields.
-- Run only after confirming that imports for all seven days are complete.
WITH bounds AS (
  SELECT id, timezone AS tz, $2::date AS start_day FROM tenants
  WHERE id = $1::uuid AND timezone = 'Asia/Jakarta'
    AND $2::date + 7 <= (now() AT TIME ZONE timezone)::date
), usage_totals AS (
  SELECT o.tenant_id, s.ingredient_id, (o.paid_at AT TIME ZONE b.tz)::date AS day,
         sum(s.total_quantity) AS used
  FROM bounds b JOIN orders o ON o.tenant_id=b.id
  JOIN order_items oi ON oi.tenant_id=o.tenant_id AND oi.order_id=o.id
  JOIN order_item_ingredient_snapshots s ON s.tenant_id=oi.tenant_id AND s.order_item_id=oi.id
  WHERE o.payment_status='paid'
    AND o.paid_at >= (b.start_day::timestamp AT TIME ZONE b.tz)
    AND o.paid_at < ((b.start_day+7)::timestamp AT TIME ZONE b.tz)
  GROUP BY 1,2,3
)
SELECT b.id AS tenant_id, i.id AS ingredient_id, b.start_day+n AS day,
       i.base_unit AS unit, coalesce(u.used,0) AS actual
FROM bounds b JOIN ingredients i ON i.tenant_id=b.id
CROSS JOIN generate_series(0,6) AS days(n)
LEFT JOIN usage_totals u ON u.tenant_id=i.tenant_id AND u.ingredient_id=i.id
 AND u.day=b.start_day+n
WHERE i.is_active OR u.used IS NOT NULL
ORDER BY i.id, day;

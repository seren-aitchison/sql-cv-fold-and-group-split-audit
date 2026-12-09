WITH group_fold_counts AS (
SELECT
group_id,
COUNT(DISTINCT fold_id) AS distinct_folds_assigned,
COUNT(*) AS n_records
FROM cv_split_assignments
GROUP BY group_id
)
SELECT
group_id,
n_records,
distinct_folds_assigned,
CASE WHEN distinct_folds_assigned > 1 THEN 'LEAKAGE_DETECTED' ELSE 'CLEAN_GROUP_ISOLATION' END AS audit_status
FROM group_fold_counts
ORDER BY group_id;

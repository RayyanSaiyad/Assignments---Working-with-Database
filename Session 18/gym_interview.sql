
# GYM INTERVIEW SQL ANSWERS
# Database: gym_db.db

# Question 1: Members who never visited

SELECT
    m.member_id,
    m.member_name
FROM members m
LEFT JOIN visits v
    ON m.member_id = v.member_id
WHERE v.visit_id IS NULL
ORDER BY m.member_id;


# Question 2: Second-highest plan fee

SELECT MAX(fee_inr) AS second_highest_fee
FROM plans
WHERE fee_inr < (
    SELECT MAX(fee_inr)
    FROM plans
);


# Question 3: Shared email addresses

SELECT
    email,
    COUNT(*) AS member_count
FROM members
GROUP BY email
HAVING COUNT(*) > 1
ORDER BY email;


# Question 4: Top 3 members by visit count within each plan

WITH visit_counts AS (
    SELECT
        m.member_id,
        m.member_name,
        m.plan_id,
        COUNT(v.visit_id) AS visit_count
    FROM members m
    LEFT JOIN visits v
        ON m.member_id = v.member_id
    GROUP BY
        m.member_id,
        m.member_name,
        m.plan_id
),
ranked_members AS (
    SELECT
        member_id,
        member_name,
        plan_id,
        visit_count,
        DENSE_RANK() OVER (
            PARTITION BY plan_id
            ORDER BY visit_count DESC
        ) AS visit_rank
    FROM visit_counts
)
SELECT
    member_id,
    member_name,
    plan_id,
    visit_count,
    visit_rank
FROM ranked_members
WHERE visit_rank <= 3
ORDER BY plan_id, visit_rank, member_id;


-- Task 3 row count: 12

# Optimization: Query plan before index
# ANALYZE visits;
# EXPLAIN QUERY PLAN
# SELECT visit_id, visit_date FROM visits WHERE member_id = 25;

# Query plan output before index:
-- (2, 0, 158, 'SCAN visits')

# Create index
CREATE INDEX IF NOT EXISTS idx_visits_member_id
ON visits (member_id);

# Update statistics
ANALYZE visits;

# Optimization: Query plan after index
# EXPLAIN QUERY PLAN
# SELECT visit_id, visit_date FROM visits WHERE member_id = 25;

# Query plan output after index:
-- (3, 0, 86, 'SEARCH visits USING INDEX idx_visits_member_id (member_id=?)')

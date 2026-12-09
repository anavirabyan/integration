-- Power BI views that need only Zoho + ClickUp (usable before Balance is connected).

-- Every deal with its stage: pipeline / funnel report.
CREATE VIEW bi.deals AS
SELECT d.zoho_id, d.name, d.stage, d.amount, d.owner, d.win_code,
       d.closing_date, d.exec_status, d.paid,
       d.created_time::date  AS created_date,
       d.modified_time::date AS modified_date
FROM dwh.deal d;

-- Every execution task with its deal: workload and overdue report.
CREATE VIEW bi.tasks AS
SELECT t.clickup_id, t.name, t.template_key, t.status, t.status_type,
       array_to_string(t.assignees, ', ') AS assignees,
       t.date_created::date AS created_date,
       t.due_date::date     AS due_date,
       t.date_done::date    AS done_date,
       (t.date_done IS NULL AND t.due_date < now())             AS overdue,
       t.zoho_deal_id, d.name AS deal_name, d.owner AS deal_owner, d.stage AS deal_stage
FROM dwh.task t
LEFT JOIN dwh.deal d ON d.zoho_id = t.zoho_deal_id;

GRANT SELECT ON bi.deals, bi.tasks TO pbi_reader;

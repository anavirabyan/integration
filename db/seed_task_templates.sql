-- ClickUp task templates per Zoho deal stage.
-- Lists are in the ClickUp space "ერთიანი სისტემა" / folder "გაყიდვების შესრულება".
-- assignee_ids stay empty until the operations team names owners. Run (idempotent):
--   python -m scripts.seed_templates
-- Names / lists / assignees / due days are to be confirmed with the operations team.
INSERT INTO ops.task_template (template_key, trigger_stage, clickup_list, name_pattern, assignee_ids, due_days) VALUES
 ('contract_prep',       'Contracting', '1100750000007149', 'ხელშეკრულება: {deal_name}',            '{}', 2),
 ('vehicle_prep',        'Closed Deal', '1100750000007150', 'ტექნიკის მომზადება: {deal_name}',       '{}', 5),
 ('vehicle_handover',    'Closed Deal', '1100750000007151', 'ტექნიკის გადაცემა: {deal_name}',         '{}', 7),
 ('aftersales_handover', 'Closed Deal', '1100750000007152', 'After-sales-ზე გადაცემა: {deal_name}',   '{}', 8)
ON CONFLICT (template_key) DO UPDATE
SET trigger_stage = EXCLUDED.trigger_stage,
    clickup_list  = EXCLUDED.clickup_list,
    name_pattern  = EXCLUDED.name_pattern,
    assignee_ids  = EXCLUDED.assignee_ids,
    due_days      = EXCLUDED.due_days;

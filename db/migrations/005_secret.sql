-- Credentials obtained at runtime (e.g. the Zoho refresh token from a one-time grant code).
-- Schema ops is not granted to pbi_reader, so Power BI cannot read this table.
CREATE TABLE IF NOT EXISTS ops.secret (
    name       text PRIMARY KEY,
    value      text NOT NULL,
    updated_at timestamptz NOT NULL DEFAULT now()
);
REVOKE ALL ON ops.secret FROM PUBLIC;

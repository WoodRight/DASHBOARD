"""initial schema

Revision ID: 0001
Revises:
"""
from alembic import op

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.execute("CREATE EXTENSION IF NOT EXISTS pgcrypto;")
    op.execute("CREATE SCHEMA IF NOT EXISTS app;")
    op.execute("CREATE SCHEMA IF NOT EXISTS analytics;")

    op.execute("""
    CREATE TYPE app.role_enum AS ENUM ('admin','executive','manager','guest');
    CREATE TYPE app.source_type AS ENUM
      ('excel','csv','gsheets','postgres','mysql','bitrix24','amocrm','onec_erp','onec_ut');
    """)

    op.execute("""
    CREATE TABLE app.organizations (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      name TEXT NOT NULL,
      slug TEXT UNIQUE NOT NULL,
      industry TEXT,
      created_at TIMESTAMPTZ DEFAULT now(),
      updated_at TIMESTAMPTZ DEFAULT now()
    );

    CREATE TABLE app.users (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      email TEXT UNIQUE NOT NULL,
      password_hash TEXT,
      full_name TEXT,
      locale TEXT DEFAULT 'ru',
      created_at TIMESTAMPTZ DEFAULT now(),
      updated_at TIMESTAMPTZ DEFAULT now()
    );

    CREATE TABLE app.memberships (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      org_id UUID NOT NULL REFERENCES app.organizations(id) ON DELETE CASCADE,
      user_id UUID NOT NULL REFERENCES app.users(id) ON DELETE CASCADE,
      role app.role_enum NOT NULL,
      scope JSONB DEFAULT '{}'::jsonb,
      created_at TIMESTAMPTZ DEFAULT now(),
      updated_at TIMESTAMPTZ DEFAULT now(),
      UNIQUE (org_id, user_id)
    );

    CREATE TABLE app.plans (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      code TEXT UNIQUE NOT NULL,
      name TEXT NOT NULL,
      price_month_cents INT DEFAULT 0,
      limits JSONB NOT NULL,
      created_at TIMESTAMPTZ DEFAULT now(),
      updated_at TIMESTAMPTZ DEFAULT now()
    );

    CREATE TABLE app.subscriptions (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      org_id UUID UNIQUE REFERENCES app.organizations(id) ON DELETE CASCADE,
      plan_id UUID REFERENCES app.plans(id),
      status TEXT DEFAULT 'trial',
      trial_end TIMESTAMPTZ,
      current_period_end TIMESTAMPTZ,
      provider TEXT,
      provider_ref TEXT,
      created_at TIMESTAMPTZ DEFAULT now(),
      updated_at TIMESTAMPTZ DEFAULT now()
    );

    CREATE TABLE app.data_sources (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      org_id UUID NOT NULL REFERENCES app.organizations(id) ON DELETE CASCADE,
      type app.source_type NOT NULL,
      name TEXT NOT NULL,
      status TEXT DEFAULT 'pending',
      config JSONB DEFAULT '{}',
      last_sync_at TIMESTAMPTZ,
      created_at TIMESTAMPTZ DEFAULT now(),
      updated_at TIMESTAMPTZ DEFAULT now()
    );

    CREATE TABLE app.uploads (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      org_id UUID NOT NULL REFERENCES app.organizations(id) ON DELETE CASCADE,
      source_id UUID REFERENCES app.data_sources(id),
      filename TEXT,
      storage_key TEXT,
      rows INT,
      status TEXT DEFAULT 'pending',
      created_at TIMESTAMPTZ DEFAULT now(),
      updated_at TIMESTAMPTZ DEFAULT now()
    );

    CREATE TABLE app.metrics (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      org_id UUID,
      key TEXT NOT NULL,
      name TEXT NOT NULL,
      definition JSONB NOT NULL,
      is_system BOOLEAN DEFAULT FALSE,
      created_at TIMESTAMPTZ DEFAULT now(),
      updated_at TIMESTAMPTZ DEFAULT now(),
      UNIQUE (org_id, key)
    );

    CREATE TABLE app.dashboards (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      org_id UUID NOT NULL REFERENCES app.organizations(id) ON DELETE CASCADE,
      title TEXT NOT NULL,
      template_key TEXT,
      layout JSONB DEFAULT '{}',
      filters JSONB DEFAULT '{}',
      created_by UUID,
      created_at TIMESTAMPTZ DEFAULT now(),
      updated_at TIMESTAMPTZ DEFAULT now()
    );

    CREATE TABLE app.widgets (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      dashboard_id UUID NOT NULL REFERENCES app.dashboards(id) ON DELETE CASCADE,
      type TEXT NOT NULL,
      title TEXT,
      position JSONB NOT NULL,
      config JSONB NOT NULL,
      created_at TIMESTAMPTZ DEFAULT now(),
      updated_at TIMESTAMPTZ DEFAULT now()
    );

    CREATE TABLE app.alerts (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      org_id UUID NOT NULL,
      metric_key TEXT NOT NULL,
      scope JSONB DEFAULT '{}',
      condition JSONB NOT NULL,
      channels JSONB NOT NULL,
      status TEXT DEFAULT 'active',
      owner_id UUID,
      created_at TIMESTAMPTZ DEFAULT now(),
      updated_at TIMESTAMPTZ DEFAULT now()
    );

    CREATE TABLE app.scheduled_reports (
      id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
      org_id UUID NOT NULL,
      dashboard_id UUID REFERENCES app.dashboards(id) ON DELETE CASCADE,
      schedule_cron TEXT NOT NULL,
      format TEXT NOT NULL,
      recipients JSONB NOT NULL,
      status TEXT DEFAULT 'active',
      created_at TIMESTAMPTZ DEFAULT now(),
      updated_at TIMESTAMPTZ DEFAULT now()
    );

    CREATE TABLE analytics.fact_sales (
      id BIGSERIAL,
      tenant_id UUID NOT NULL,
      date DATE NOT NULL,
      manager_id TEXT,
      branch_id TEXT,
      product_id TEXT,
      channel_id TEXT,
      stage TEXT,
      amount NUMERIC(18,2),
      cost NUMERIC(18,2),
      qty NUMERIC(18,3),
      ingested_at TIMESTAMPTZ DEFAULT now(),
      PRIMARY KEY (tenant_id, id)
    );
    CREATE INDEX ix_fact_sales_tenant_date ON analytics.fact_sales(tenant_id, date);
    CREATE INDEX ix_fact_sales_tenant_branch ON analytics.fact_sales(tenant_id, branch_id);
    CREATE INDEX ix_fact_sales_tenant_manager ON analytics.fact_sales(tenant_id, manager_id);
    """)


def downgrade():
    op.execute("DROP SCHEMA IF EXISTS analytics CASCADE;")
    op.execute("DROP SCHEMA IF EXISTS app CASCADE;")
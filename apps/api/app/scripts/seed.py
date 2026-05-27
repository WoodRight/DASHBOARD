"""Seed: системные метрики + планы + демо-данные продаж."""
import asyncio
import datetime as dt
import random
import uuid
from sqlalchemy import select, text
from app.core.db import AsyncSessionLocal
from app.models import Metric, Plan, Organization


SYSTEM_METRICS = [
    {"key": "revenue", "name": "Выручка",
     "definition": {"format": "currency_rub", "fact_table": "fact_sales"}},
    {"key": "gross_profit", "name": "Валовая прибыль",
     "definition": {"format": "currency_rub", "fact_table": "fact_sales"}},
    {"key": "margin_pct", "name": "Маржа %", "definition": {"format": "percent"}},
    {"key": "aov", "name": "Средний чек", "definition": {"format": "currency_rub"}},
    {"key": "deals_count", "name": "Сделок", "definition": {"format": "number"}},
]

PLANS = [
    {"code": "starter", "name": "Старт", "price_month_cents": 290000,
     "limits": {"users": 3, "dashboards": 3, "sources": 1, "alerts": 3}},
    {"code": "business", "name": "Бизнес", "price_month_cents": 790000,
     "limits": {"users": 10, "dashboards": 10, "sources": 5, "alerts": 20}},
    {"code": "pro", "name": "Профи", "price_month_cents": 1990000,
     "limits": {"users": 30, "dashboards": -1, "sources": -1, "alerts": -1}},
]

BRANCHES = ["Москва", "Санкт-Петербург", "Казань", "Новосибирск", "Екатеринбург"]
MANAGERS = ["Иванов", "Петров", "Сидоров", "Кузнецова", "Смирнов"]
PRODUCTS = ["Продукт A", "Продукт B", "Продукт C", "Продукт D"]


async def main():
    async with AsyncSessionLocal() as db:
        # System metrics
        for m in SYSTEM_METRICS:
            exists = (await db.execute(
                select(Metric).where(Metric.key == m["key"], Metric.org_id.is_(None))
            )).scalar_one_or_none()
            if not exists:
                db.add(Metric(key=m["key"], name=m["name"], definition=m["definition"], is_system=True))

        # Plans
        for p in PLANS:
            exists = (await db.execute(select(Plan).where(Plan.code == p["code"]))).scalar_one_or_none()
            if not exists:
                db.add(Plan(**p))

        await db.commit()

        # Demo sales data: для всех существующих организаций
        orgs = (await db.execute(select(Organization))).scalars().all()
        for org in orgs:
            count = (await db.execute(
                text("SELECT COUNT(*) FROM analytics.fact_sales WHERE tenant_id = :tid"),
                {"tid": str(org.id)},
            )).scalar() or 0
            if count > 0:
                continue
            print(f"Генерируем демо-данные для {org.name}...")
            today = dt.date.today()
            rows = []
            for d in range(60):
                day = today - dt.timedelta(days=d)
                for _ in range(random.randint(8, 25)):
                    amount = random.randint(5000, 100000)
                    cost = int(amount * random.uniform(0.55, 0.8))
                    rows.append({
                        "tenant_id": str(org.id),
                        "date": day,
                        "manager_id": random.choice(MANAGERS),
                        "branch_id": random.choice(BRANCHES),
                        "product_id": random.choice(PRODUCTS),
                        "channel_id": random.choice(["online", "offline", "partner"]),
                        "stage": "won",
                        "amount": amount,
                        "cost": cost,
                        "qty": 1,
                    })
            await db.execute(
                text("""
                INSERT INTO analytics.fact_sales
                (tenant_id, date, manager_id, branch_id, product_id, channel_id, stage, amount, cost, qty)
                VALUES (:tenant_id, :date, :manager_id, :branch_id, :product_id, :channel_id, :stage, :amount, :cost, :qty)
                """),
                rows,
            )
            await db.commit()
            print(f"  → {len(rows)} строк")

    print("Seed готов.")


if __name__ == "__main__":
    asyncio.run(main()) 

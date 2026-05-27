from typing import Any

TEMPLATES: dict[str, list[dict[str, Any]]] = {
    "executive_overview": [
        {"type": "kpi_card", "title": "Выручка",
         "position": {"x": 0, "y": 0, "w": 3, "h": 2},
         "config": {"metric": "revenue"}},
        {"type": "kpi_card", "title": "Валовая прибыль",
         "position": {"x": 3, "y": 0, "w": 3, "h": 2},
         "config": {"metric": "gross_profit"}},
        {"type": "kpi_card", "title": "Маржа %",
         "position": {"x": 6, "y": 0, "w": 3, "h": 2},
         "config": {"metric": "margin_pct"}},
        {"type": "kpi_card", "title": "Средний чек",
         "position": {"x": 9, "y": 0, "w": 3, "h": 2},
         "config": {"metric": "aov"}},
        {"type": "line_chart", "title": "Выручка по дням",
         "position": {"x": 0, "y": 2, "w": 8, "h": 4},
         "config": {"metric": "revenue", "dimension": "date"}},
        {"type": "bar_chart", "title": "Топ-5 филиалов по выручке",
         "position": {"x": 8, "y": 2, "w": 4, "h": 4},
         "config": {"metric": "revenue", "dimension": "branch", "limit": 5}},
    ],
    "sales_performance": [
        {"type": "kpi_card", "title": "Сделок",
         "position": {"x": 0, "y": 0, "w": 3, "h": 2},
         "config": {"metric": "deals_count"}},
        {"type": "kpi_card", "title": "Средний чек",
         "position": {"x": 3, "y": 0, "w": 3, "h": 2},
         "config": {"metric": "aov"}},
        {"type": "kpi_card", "title": "Выручка",
         "position": {"x": 6, "y": 0, "w": 6, "h": 2},
         "config": {"metric": "revenue"}},
        {"type": "bar_chart", "title": "Лидеры по выручке",
         "position": {"x": 0, "y": 2, "w": 12, "h": 4},
         "config": {"metric": "revenue", "dimension": "manager", "limit": 10}},
    ],
    "plan_vs_fact": [
        {"type": "kpi_card", "title": "Выручка (факт)",
         "position": {"x": 0, "y": 0, "w": 6, "h": 2},
         "config": {"metric": "revenue"}},
        {"type": "kpi_card", "title": "Маржа %",
         "position": {"x": 6, "y": 0, "w": 6, "h": 2},
         "config": {"metric": "margin_pct"}},
        {"type": "bar_chart", "title": "Выручка по филиалам",
         "position": {"x": 0, "y": 2, "w": 12, "h": 4},
         "config": {"metric": "revenue", "dimension": "branch"}},
    ],
}


def instantiate_template(key: str) -> list[dict[str, Any]]:
    return [dict(w) for w in TEMPLATES.get(key, [])] 

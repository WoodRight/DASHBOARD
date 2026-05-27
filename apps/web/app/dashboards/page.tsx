"use client";
import { useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { Sidebar } from "@/components/Sidebar";
import { api } from "@/lib/api";
import { LABELS } from "@/lib/labels";

type Dash = { id: string; title: string; template_key?: string | null };

export default function DashboardsPage() {
  const router = useRouter();
  const [data, setData] = useState<Dash[] | null>(null);
  const [creating, setCreating] = useState(false);

  useEffect(() => {
    if (!localStorage.getItem("access_token")) {
      router.push("/login");
      return;
    }
    api<Dash[]>("/dashboards").then(setData).catch(() => setData([]));
  }, [router]);

  async function createFromTemplate(template_key: string, title: string) {
    setCreating(true);
    try {
      const d = await api<Dash>("/dashboards", {
        method: "POST",
        body: JSON.stringify({ title, template_key }),
      });
      router.push(`/dashboards/${d.id}`);
    } catch (e: any) {
      alert(e.message);
    } finally {
      setCreating(false);
    }
  }

  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <main className="flex-1 p-6">
        <h1 className="text-2xl font-semibold mb-4">{LABELS.nav.dashboards}</h1>

        {data === null ? (
          <div>Загрузка...</div>
        ) : data.length === 0 ? (
          <div className="bg-white border rounded-lg p-6">
            <p className="text-slate-600 mb-4">{LABELS.empty.noDashboards}</p>
            <h2 className="font-medium mb-3">Создайте дашборд из шаблона:</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
              <button
                disabled={creating}
                onClick={() => createFromTemplate("executive_overview", "Обзор для руководителя")}
                className="border rounded p-4 text-left hover:bg-slate-50"
              >
                <div className="font-medium">Обзор для руководителя</div>
                <div className="text-xs text-slate-500 mt-1">KPI + динамика + топ филиалов</div>
              </button>
              <button
                disabled={creating}
                onClick={() => createFromTemplate("sales_performance", "Продажи")}
                className="border rounded p-4 text-left hover:bg-slate-50"
              >
                <div className="font-medium">Продажи</div>
                <div className="text-xs text-slate-500 mt-1">Менеджеры, средний чек</div>
              </button>
              <button
                disabled={creating}
                onClick={() => createFromTemplate("plan_vs_fact", "План / Факт")}
                className="border rounded p-4 text-left hover:bg-slate-50"
              >
                <div className="font-medium">План / Факт</div>
                <div className="text-xs text-slate-500 mt-1">Выручка по филиалам</div>
              </button>
            </div>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
            {data.map((d) => (
              <Link
                key={d.id}
                href={`/dashboards/${d.id}`}
                className="bg-white border rounded-lg p-4 hover:shadow-sm"
              >
                <div className="font-medium">{d.title}</div>
                <div className="text-xs text-slate-500 mt-1">
                  {d.template_key || "Свой дашборд"}
                </div>
              </Link>
            ))}
          </div>
        )}
      </main>
    </div>
  );
} 

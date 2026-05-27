"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import ReactECharts from "echarts-for-react";
import { Sidebar } from "@/components/Sidebar";
import { api } from "@/lib/api";

type Widget = {
  id: string;
  type: string;
  title: string | null;
  position: { x: number; y: number; w: number; h: number };
  config: any;
};

type Dashboard = { id: string; title: string; widgets: Widget[] };

export default function DashboardPage({ params }: { params: { id: string } }) {
  const router = useRouter();
  const [dash, setDash] = useState<Dashboard | null>(null);

  useEffect(() => {
    if (!localStorage.getItem("access_token")) {
      router.push("/login");
      return;
    }
    api<Dashboard>(`/dashboards/${params.id}`).then(setDash);
  }, [params.id, router]);

  if (!dash) return <div className="p-6">Загрузка...</div>;

  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <main className="flex-1 p-6">
        <h1 className="text-2xl font-semibold mb-4">{dash.title}</h1>
        <div className="grid grid-cols-12 gap-3 auto-rows-[80px]">
          {dash.widgets.map((w) => (
            <div
              key={w.id}
              className="bg-white border rounded-lg p-3 overflow-hidden"
              style={{
                gridColumn: `${w.position.x + 1} / span ${w.position.w}`,
                gridRow: `${w.position.y + 1} / span ${w.position.h}`,
              }}
            >
              <WidgetView widget={w} />
            </div>
          ))}
        </div>
      </main>
    </div>
  );
}

function WidgetView({ widget }: { widget: Widget }) {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    api(`/widgets/${widget.id}/query`, {
      method: "POST",
      body: JSON.stringify({ filters: {} }),
    })
      .then(setData)
      .catch(() => setData({ error: true }));
  }, [widget.id]);

  if (widget.type === "kpi_card") {
    return (
      <div>
        <div className="text-sm text-slate-500">{widget.title}</div>
        <div className="text-2xl font-semibold mt-1">
          {data?.value !== undefined
            ? new Intl.NumberFormat("ru-RU", { maximumFractionDigits: 0 }).format(data.value)
            : "—"}
        </div> 

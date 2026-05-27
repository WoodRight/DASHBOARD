"use client";
import Link from "next/link";
import { useEffect, useState } from "react";
import { Sidebar } from "@/components/Sidebar";
import { LABELS } from "@/lib/labels";

export default function HomePage() {
  const [authed, setAuthed] = useState<boolean | null>(null);

  useEffect(() => {
    setAuthed(!!localStorage.getItem("access_token"));
  }, []);

  if (authed === null) return null;

  if (!authed) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="bg-white border rounded-lg p-8 max-w-md text-center space-y-4">
          <h1 className="text-2xl font-semibold">SMB Аналитика</h1>
          <p className="text-slate-600">Управленческая аналитика для бизнеса</p>
          <div className="flex gap-2 justify-center">
            <Link href="/login" className="bg-primary text-white px-4 py-2 rounded">
              {LABELS.buttons.login}
            </Link>
            <Link href="/register" className="border px-4 py-2 rounded">
              {LABELS.buttons.register}
            </Link>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="flex min-h-screen">
      <Sidebar />
      <main className="flex-1 p-6">
        <h1 className="text-2xl font-semibold mb-4">{LABELS.nav.home}</h1>
        <p className="text-slate-600 mb-6">Добро пожаловать в SMB Аналитику!</p>
        <Link href="/dashboards" className="bg-primary text-white px-4 py-2 rounded inline-block">
          Перейти к дашбордам →
        </Link>
      </main>
    </div>
  );
} 

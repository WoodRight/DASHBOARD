 
"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { auth, saveTokens } from "@/lib/api";
import { LABELS } from "@/lib/labels";

export default function LoginPage() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    setError(null);
    try {
      const r = await auth.login(email, password);
      saveTokens(r.access_token, r.refresh_token);
      router.push("/dashboards");
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center">
      <form onSubmit={submit} className="bg-white border rounded-lg p-6 w-full max-w-sm space-y-4">
        <h1 className="text-xl font-semibold">Вход</h1>
        <input
          className="w-full border rounded px-3 py-2"
          placeholder="Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />
        <input
          className="w-full border rounded px-3 py-2"
          placeholder="Пароль"
          type="password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
        {error && <div className="text-rose-600 text-sm">{error}</div>}
        <button disabled={loading} className="w-full bg-primary text-white rounded px-3 py-2">
          {loading ? "..." : LABELS.buttons.login}
        </button>
        <div className="text-sm text-center">
          Нет аккаунта?{" "}
          <Link href="/register" className="text-primary underline">
            {LABELS.buttons.register}
          </Link>
        </div>
      </form>
    </div>
  );
}
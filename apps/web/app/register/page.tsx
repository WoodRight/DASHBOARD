"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";
import { auth, saveTokens } from "@/lib/api";
import { LABELS } from "@/lib/labels";

export default function RegisterPage() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [orgName, setOrgName] = useState("");
  const [fullName, setFullName] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    setError(null);
    try {
      const r = await auth.register({
        email,
        password,
        org_name: orgName,
        full_name: fullName,
      });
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
        <h1 className="text-xl font-semibold">Регистрация</h1>
        <input
          className="w-full border rounded px-3 py-2"
          placeholder="Название компании"
          value={orgName}
          onChange={(e) => setOrgName(e.target.value)}
          required
        />
        <input
          className="w-full border rounded px-3 py-2"
          placeholder="Ваше имя"
          value={fullName}
          onChange={(e) => setFullName(e.target.value)}
        />
        <input
          className="w-full border rounded px-3 py-2"
          placeholder="Email"
          type="email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          required
        />
        <input
          className="w-full border rounded px-3 py-2"
          placeholder="Пароль (мин. 8 симв.)"
          type="password"
          minLength={8}
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          required
        />
        {error && <div className="text-rose-600 text-sm">{error}</div>}
        <button disabled={loading} className="w-full bg-primary text-white rounded px-3 py-2">
          {loading ? "..." : LABELS.buttons.register}
        </button>
        <div className="text-sm text-center">
          Уже есть аккаунт?{" "}
          <Link href="/login" className="text-primary underline">
            {LABELS.buttons.login}
          </Link>
        </div>
      </form>
    </div>
  );
} 

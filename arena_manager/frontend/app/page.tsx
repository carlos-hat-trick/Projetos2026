import Link from "next/link";
import Nav from "@/components/Nav";
import { Trophy, Users, CalendarCheck, ArrowUpRight } from "lucide-react";
import { api, Campeonato, Equipe } from "@/lib/api";
async function carregar(){
  try { const [c,e] = await Promise.all([api<Campeonato[]>("/campeonatos"),api<Equipe[]>("/equipes")]); return {c,e}; }
  catch { return {c:[],e:[]}; }
}
export default async function Home(){
  const {c,e}=await carregar();
  return <main className="max-w-7xl mx-auto p-5 md:p-8 grid md:grid-cols-[230px_1fr] gap-6">
    <Nav/><section>
      <header className="mb-8"><p className="text-emerald-400 text-sm font-semibold tracking-widest">PAINEL DE CONTROLE</p><h1 className="text-3xl md:text-4xl font-bold mt-2">Visão geral</h1><p className="muted mt-2">Organize competições, acompanhe partidas e veja resultados.</p></header>
      <div className="grid sm:grid-cols-3 gap-4 mb-7">
        {[{label:"Campeonatos publicados",value:c.length,Icon:Trophy},{label:"Equipes cadastradas",value:e.length,Icon:Users},{label:"Plataforma",value:"Ativa",Icon:CalendarCheck}].map(x=><div className="panel p-5" key={x.label}><x.Icon className="text-emerald-400 mb-4"/><p className="muted text-sm">{x.label}</p><b className="text-2xl">{x.value}</b></div>)}
      </div>
      <div className="flex items-center justify-between mb-4"><h2 className="text-xl font-bold">Campeonatos</h2><Link href="/campeonatos" className="text-emerald-400 text-sm">Ver todos <ArrowUpRight className="inline" size={15}/></Link></div>
      <div className="grid lg:grid-cols-2 gap-4">{c.map(x=><Link href={`/campeonatos/${x.id}`} className="panel p-5 hover:border-emerald-500" key={x.id}><div className="flex justify-between"><span className="text-xs text-emerald-300">{x.modalidade || "Esporte"}</span><span className="text-xs muted">{x.status}</span></div><h3 className="font-bold text-xl mt-3">{x.nome}</h3><p className="muted text-sm mt-2">{x.descricao || x.local || "Competição esportiva"}</p></Link>)}
      {c.length===0&&<div className="panel p-6 muted">A API ainda não retornou campeonatos. Inicie o backend e carregue os dados demonstrativos.</div>}</div>
    </section>
  </main>
}

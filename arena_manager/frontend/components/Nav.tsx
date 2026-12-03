import Link from "next/link";
import { Trophy, LayoutDashboard, Users, CalendarDays } from "lucide-react";
export default function Nav(){return <aside className="panel p-5 h-fit">
  <div className="flex items-center gap-3 mb-8"><div className="bg-emerald-500 p-2 rounded-xl text-black"><Trophy/></div><div><b className="text-lg">ARENA</b><div className="text-xs muted">MANAGER</div></div></div>
  <nav className="grid gap-2 text-sm">
    <Link className="p-3 rounded-lg hover:bg-emerald-950" href="/"><LayoutDashboard className="inline mr-2" size={17}/>Visão geral</Link>
    <Link className="p-3 rounded-lg hover:bg-emerald-950" href="/campeonatos"><Trophy className="inline mr-2" size={17}/>Campeonatos</Link>
    <Link className="p-3 rounded-lg hover:bg-emerald-950" href="/equipes"><Users className="inline mr-2" size={17}/>Equipes</Link>
  </nav>
  <div className="mt-8 text-xs muted"><CalendarDays className="inline mr-2" size={14}/>Plataforma esportiva</div>
</aside>}

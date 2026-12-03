import Link from "next/link";
import Nav from "@/components/Nav";
import {api,Campeonato} from "@/lib/api";
export default async function Campeonatos(){
 let dados:Campeonato[]=[]; try{dados=await api<Campeonato[]>("/campeonatos")}catch{}
 return <main className="max-w-7xl mx-auto p-5 md:p-8 grid md:grid-cols-[230px_1fr] gap-6"><Nav/><section><p className="text-emerald-400 text-sm tracking-widest">COMPETIÇÕES</p><h1 className="text-3xl font-bold mt-2 mb-6">Campeonatos</h1><div className="grid md:grid-cols-2 gap-4">{dados.map(c=><Link className="panel p-5 hover:border-emerald-500" href={`/campeonatos/${c.id}`} key={c.id}><span className="text-xs text-emerald-300">{c.modalidade}</span><h2 className="font-bold text-xl mt-2">{c.nome}</h2><p className="muted text-sm mt-2">{c.descricao}</p><p className="text-xs mt-4">{c.status}</p></Link>)}</div>{!dados.length&&<p className="muted">Nenhum campeonato público encontrado. Verifique se o backend está ativo e se os dados de demonstração foram carregados.</p>}</section></main>
}

const API = process.env.NEXT_PUBLIC_API_URL || "http://localhost:5000/api";
export async function api<T>(path:string, options:RequestInit = {}):Promise<T>{
  const token = typeof window !== "undefined" ? localStorage.getItem("arena_token") : null;
  const headers:Record<string,string> = {"Content-Type":"application/json", ...(options.headers as Record<string,string> || {})};
  if(token) headers.Authorization = `Bearer ${token}`;
  const response = await fetch(`${API}${path}`, {...options, headers, cache:"no-store"});
  const data = await response.json().catch(()=>({erro:"Resposta inválida da API"}));
  if(!response.ok) throw new Error(data.erro || "Não foi possível concluir a operação.");
  return data as T;
}
export type Campeonato = {id:number;nome:string;descricao?:string;status:string;modalidade?:string;local?:string;publicado:boolean};
export type Equipe = {id:number;nome:string;sigla?:string;cidade?:string;total_atletas:number};
export type Classificacao = {equipe_id:number;equipe:string;jogos:number;vitorias:number;empates:number;derrotas:number;pontos_pro:number;pontos_contra:number;saldo:number;pontos:number};
export type Partida = {id:number;equipe_casa:string;equipe_visitante:string;placar_casa:number|null;placar_visitante:number|null;status:string;data_hora:string|null;local:string|null};

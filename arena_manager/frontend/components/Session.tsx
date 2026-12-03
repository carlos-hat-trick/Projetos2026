"use client";
import {useEffect,useState} from "react";
export function useSession(){
 const [token,setToken]=useState<string|null>(null);
 useEffect(()=>{setToken(localStorage.getItem("arena_token"));},[]);
 function save(value:string){localStorage.setItem("arena_token",value);setToken(value);}
 function clear(){localStorage.removeItem("arena_token");setToken(null);}
 return {token,save,clear};
}

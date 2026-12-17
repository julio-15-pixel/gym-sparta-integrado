import React,{useState} from 'react';
import {NavLink,Navigate,Outlet,useLocation} from 'react-router-dom';
import {Button} from './UI';
const items=[['dashboard','Inicio'],['clientes','Clientes'],['pagos','Pagos'],['gastos','Gastos'],['alertas','Alertas'],['reportes','Reportes']];
// La API también comprueba la sesión; la ruta protegida solo controla la vista.
export function ProtectedRoute({isAuthenticated,children}){return isAuthenticated?children:<Navigate to="/login" replace/>}
export function Sidebar({items,onLogout}){return <aside className="sidebar"><h2>GYM SPARTA</h2>{items.map(([path,label])=><NavLink key={path} to={'/'+path}>{label}</NavLink>)}<Button onClick={onLogout}>Cerrar sesión</Button></aside>}
export function Header({title,onMenuToggle}){return <header><button className="mobile-toggle btn btn-outline-dark" onClick={onMenuToggle}>☰</button><h1>{title}</h1></header>}
export function MobileMenu({items,open,onClose,onLogout}){return open&&<nav className="mobile-nav">{items.map(([path,label])=><NavLink key={path} to={'/'+path} onClick={onClose}>{label}</NavLink>)}<Button onClick={onLogout}>Cerrar sesión</Button></nav>}
export function AppLayout({admin,onLogout}){const [open,setOpen]=useState(false);const loc=useLocation();return <><Sidebar items={items} onLogout={onLogout}/><main><Header title={items.find(x=>'/'+x[0]===loc.pathname)?.[1]||'Gym Sparta'} onMenuToggle={()=>setOpen(!open)}/><MobileMenu items={items} open={open} onClose={()=>setOpen(false)} onLogout={onLogout}/><Outlet/></main></>}

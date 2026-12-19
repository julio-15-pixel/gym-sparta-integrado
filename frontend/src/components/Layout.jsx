import React,{useEffect,useState} from 'react';
import {NavLink,Navigate,Outlet,useLocation,Link} from 'react-router-dom';
import {Button,BrandLogo} from './UI';
import {useMembershipAlerts} from '../hooks/useMembershipAlerts';
const items=[['dashboard','Inicio'],['clientes','Clientes'],['pagos','Pagos'],['gastos','Gastos'],['alertas','Alertas'],['reportes','Reportes']];
// La API también comprueba la sesión; la ruta protegida solo controla la vista.
export function ProtectedRoute({isAuthenticated,children}){return isAuthenticated?children:<Navigate to="/login" replace/>}
function MenuLinks({items,onClose,alertCount=0}) {
  return items.map(([path,label])=><NavLink key={path} to={'/'+path} onClick={onClose}>{label}{path==='alertas'&&alertCount>0&&<span className="badge text-bg-danger nav-alert-count" aria-label={alertCount+' alertas'}>{alertCount}</span>}</NavLink>);
}
export function Sidebar({items,onLogout,alertCount}){return <aside className="sidebar"><h2 className="sidebar-brand"><BrandLogo light className="brand-logo-sidebar"/></h2><MenuLinks {...{items,alertCount}}/><Button onClick={onLogout}>Cerrar sesión</Button></aside>}
export function Header({title,onMenuToggle}){return <header><button className="mobile-toggle btn btn-outline-dark" aria-label="Abrir o cerrar menú" onClick={onMenuToggle}>☰</button><h1>{title}</h1></header>}
export function MobileMenu({items,open,onClose,onLogout,alertCount}){return open&&<nav className="mobile-nav"><div className="mobile-brand"><BrandLogo light className="brand-logo-mobile"/></div><MenuLinks {...{items,onClose,alertCount}}/><Button onClick={onLogout}>Cerrar sesión</Button></nav>}
// El aviso permanece ocho segundos y se desmonta tras la animación de salida.
function TimedExpirationNotice({upcoming}) {
  const [phase,setPhase]=useState('entering');
  useEffect(()=>{
    let exitTimer;
    const displayTimer=setTimeout(()=>{
      setPhase('leaving');
      exitTimer=setTimeout(()=>setPhase('hidden'),400);
    },8000);
    return ()=>{
      clearTimeout(displayTimer);
      clearTimeout(exitTimer);
    };
  },[]);
  if(phase==='hidden') return null;
  return <div className={'expiration-notice-motion is-'+phase}>
    <div className="expiration-notice-clip">
      <section className="expiration-notice" aria-label="Membresías próximas a vencer">
        <div className="expiration-notice-header">
          <h2>ALERTA <span aria-hidden="true">⚠️</span></h2>
          <Link to="/alertas">Ver alertas</Link>
        </div>
        <ul className="expiration-notice-list">
          {upcoming.map(alert=><li key={alert.id}>
            <strong>{alert.client}</strong>
            <span className="expiration-notice-status">Próximo a vencer</span>
          </li>)}
        </ul>
      </section>
    </div>
  </div>;
}
// Una consulta periódica con los mismos identificadores no reinicia el aviso.
// Volver a Inicio o recibir un nuevo conjunto de alertas sí inicia otro aviso.
function ExpirationNotice({alerts,alertsError}) {
  const upcoming=alerts?.filter(a=>a.type==='por_vencer')||[];
  const noticeKey=JSON.stringify(upcoming.map(a=>a.id).sort());
  return <div aria-live="polite" aria-atomic="true">
    {alertsError?<p className="text-danger" role="status">No se pudieron actualizar las alertas. <Link to="/alertas">Consultar alertas</Link>.</p>:
      upcoming.length>0&&<TimedExpirationNotice key={noticeKey} upcoming={upcoming}/>}
  </div>;
}
export function AppLayout({admin,onLogout}){
  const [open,setOpen]=useState(false);
  const loc=useLocation();
  const alertContext=useMembershipAlerts(loc.pathname);
  const alertCount=alertContext.alerts?.length||0;
  return <><Sidebar items={items} onLogout={onLogout} alertCount={alertCount}/><main>
    <Header title={items.find(x=>'/'+x[0]===loc.pathname)?.[1]||'Gym Sparta'} onMenuToggle={()=>setOpen(!open)}/>
    <MobileMenu items={items} open={open} onClose={()=>setOpen(false)} onLogout={onLogout} alertCount={alertCount}/>
    {loc.pathname==='/dashboard'&&<ExpirationNotice {...alertContext}/>}
    <Outlet context={alertContext}/>
  </main></>;
}

import React,{useEffect,useState} from 'react';
import {createRoot} from 'react-dom/client';
import {BrowserRouter,Routes,Route,Navigate} from 'react-router-dom';
import 'bootstrap/dist/css/bootstrap.min.css';
import './assets/style.css';
import {api} from './services/api';
import {ProtectedRoute,AppLayout} from './components/Layout';
import {LoginPage,DashboardPage,ClientsPage,PaymentsPage,ExpensesPage,AlertsPage,ReportsPage} from './pages/Pages';
// Raíz de navegación y sesión administrativa.
function App(){const [admin,setAdmin]=useState(undefined),[error,setError]=useState('');useEffect(()=>{api('/session').then(r=>setAdmin(r.admin)).catch(e=>{setError(e.message);setAdmin(null)})},[]);if(admin===undefined)return <p>Cargando sesión…</p>;return <BrowserRouter>{error&&<p role="alert">{error}</p>}<Routes><Route path="/login" element={admin?<Navigate to="/dashboard"/>:<LoginPage onLogin={async v=>setAdmin((await api('/login','POST',v)).admin)}/>}/><Route element={<ProtectedRoute isAuthenticated={!!admin}><AppLayout admin={admin} onLogout={async()=>{try{await api('/logout','POST',{});setAdmin(null)}catch(e){setError(e.message)}}}/></ProtectedRoute>}><Route path="/dashboard" element={<DashboardPage/>}/><Route path="/clientes" element={<ClientsPage/>}/><Route path="/pagos" element={<PaymentsPage/>}/><Route path="/gastos" element={<ExpensesPage/>}/><Route path="/alertas" element={<AlertsPage/>}/><Route path="/reportes" element={<ReportsPage/>}/></Route><Route path="*" element={<Navigate to="/dashboard" replace/>}/></Routes></BrowserRouter>}
createRoot(document.getElementById('root')).render(<App/>);

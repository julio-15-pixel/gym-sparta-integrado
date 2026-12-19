import React,{useState} from 'react';
import gymLogo from '../assets/gym-esparta-logo.png';
import {wholeMoneyPattern,normalizeMoneyInput,groupMoneyInput} from '../services/money';
// Controles compartidos para mantener consistencia visual.
export function BrandLogo({light=false,className=''}) {
  return <img src={gymLogo} width="512" height="512" alt="Gym Esparta" className={['brand-logo',light?'brand-logo-light':'',className].filter(Boolean).join(' ')}/>;
}
export function Button({children,onClick,type='button',disabled,feedback='idle'}){return <button className={'btn btn-dark feedback-'+feedback} aria-busy={feedback==='pending'||undefined} {...{onClick,type,disabled}}>{children}</button>}
function MoneyInput({value,onChange,required}) {
  const [focused,setFocused]=useState(false);
  return <input className="form-control" type="text" inputMode="numeric" required={required}
    pattern={wholeMoneyPattern} title="Introduce pesos enteros, sin decimales."
    value={focused?value:groupMoneyInput(value)}
    onFocus={()=>setFocused(true)} onBlur={()=>setFocused(false)}
    onChange={e=>onChange(normalizeMoneyInput(e.target.value))}/>;
}
export function Input({label,value,onChange,error,type='text',required=true}){return <label className="field">{label}{type==='money'?<MoneyInput {...{value,onChange,required}}/>:<input className="form-control" {...{value,type,required}} onChange={e=>onChange(e.target.value)}/>}{error&&<small>{error}</small>}</label>}
export function Select({options,value,onChange,label}){return <label className="field">{label}<select className="form-select" required value={value} onChange={e=>onChange(e.target.value)}><option value="" disabled hidden>Seleccionar</option>{options.map(o=><option key={o.value} value={o.value}>{o.label}</option>)}</select></label>}
export function Modal({open,title,children,onClose}){return open&&<div className="overlay"><section role="dialog" aria-label={title} className="panel"><h2>{title}</h2>{children}<Button onClick={onClose}>Cerrar</Button></section></div>}
export function StatusBadge({status}){return <span className={'badge '+(status==='pagado'?'text-bg-success':status==='anulado'?'text-bg-secondary':'text-bg-warning')}>{status}</span>}
export function Notification({message}){return message&&<div role="alert" className="alert alert-secondary">{message}</div>}
export function LoadingSpinner(){return <p role="status">Cargando…</p>}
export function EmptyState(){return <p className="text-secondary">No hay registros.</p>}
export function SearchBar({value,onChange,placeholder}){return <input aria-label="Buscar" className="form-control" {...{value,placeholder}} onChange={e=>onChange(e.target.value)}/>}
export function MembershipBadge({state}){return <span className="badge text-bg-secondary">{state?.replace(/_/g,' ')}</span>}

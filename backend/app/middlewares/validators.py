from datetime import date
from flask import request

def body():
    data = request.get_json()
    if not isinstance(data, dict):
        raise ValueError('Se requiere un objeto JSON')
    return data

def optional_text(value):
    if not isinstance(value, str):
        raise ValueError('Se requiere texto')
    return value.strip()
def required(v):
    if not isinstance(v,str) or not v.strip(): raise ValueError('Campo obligatorio')
    return v.strip()
def money(v):
    if isinstance(v,bool) or not isinstance(v,int) or v<=0: raise ValueError('Importe entero positivo requerido')
    return v
def day(v): return date.fromisoformat(v)

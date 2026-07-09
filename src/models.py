from dataclasses import dataclass

@dataclass
class Lancamento:
    descricao: str
    valor: str
    data: str
    tipo: str
    categoria: str
    status: str
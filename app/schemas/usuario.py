"""Contrato JSON de usuário e de sessão (login)."""
 
from pydantic import EmailStr, Field, field_validator
from app.core.security import LIMITE_BYTES_SENHA
from app.schemas.base import DataHoraUTC, EsquemaDeEntrada, EsquemaDeSaida
 
 
class UsuarioCreate(EsquemaDeEntrada):
    nome: str = Field(min_length=1, max_length=120)
    email: EmailStr
    senha: str = Field(min_length=6)
 
    @field_validator("senha")
    @classmethod
    def validar_limite_bytes(cls, v: str) -> str:
        if len(v.encode("utf-8")) > LIMITE_BYTES_SENHA:
            raise ValueError(f"A senha não pode ultrapassar {LIMITE_BYTES_SENHA} bytes.")
        return v
 
 
class UsuarioOut(EsquemaDeSaida):
    id: int
    nome: str
    email: str
    criado_em: DataHoraUTC
 
 
class UsuarioLogin(EsquemaDeEntrada):
    email: EmailStr
    senha: str
 
 
class SessaoOut(EsquemaDeSaida):
    access_token: str
    token_type: str = "bearer"
    expira_em: DataHoraUTC
    usuario: UsuarioOut
 
 
# ------------------------------------------------------ Recuperação de senha
 
 
class EsqueciSenhaIn(EsquemaDeEntrada):
    """Pedido do link de redefinição."""
 
    email: EmailStr
 
 
class RedefinirSenhaIn(EsquemaDeEntrada):
    """O token que veio no link e a senha nova."""
 
    token: str = Field(min_length=1)
    nova_senha: str = Field(min_length=6)
 
    @field_validator("nova_senha")
    @classmethod
    def _senha_cabe_no_bcrypt(cls, senha: str) -> str:
        """Mesma regra do cadastro: até 72 bytes."""
        if len(senha.encode("utf-8")) > LIMITE_BYTES_SENHA:
            raise ValueError(f"A senha pode ter no máximo {LIMITE_BYTES_SENHA} bytes.")
        return senha
 
 
class MensagemOut(EsquemaDeSaida):
    """Resposta que traz só uma frase, pronta para mostrar na tela."""
 
    mensagem: str
 
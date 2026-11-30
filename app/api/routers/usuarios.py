"""Endpoints de usuário: cadastro, login, quem sou eu e recuperação de senha."""
 
from typing import Annotated
from fastapi import APIRouter, Depends
from app.api.dependencies import (
    UsuarioAtual,
    obter_senha_servico,
    obter_usuario_servico,
)
from app.schemas import (
    EsqueciSenhaIn,
    MensagemOut,
    RedefinirSenhaIn,
    SessaoOut,
    UsuarioCreate,
    UsuarioLogin,
    UsuarioOut,
)
from app.services import SenhaServico, UsuarioServico
 
router = APIRouter(prefix="/usuarios", tags=["Usuários"])
 
 
@router.post(
    "",
    response_model=UsuarioOut,
    status_code=201,
    summary="Cadastrar usuário",
    responses={409: {"description": "E-mail já cadastrado"}},
)
def cadastrar_usuario(
    dados: UsuarioCreate,
    servico: Annotated[UsuarioServico, Depends(obter_usuario_servico)],
):
    """Cria uma conta. O cadastro não faz login automaticamente."""
    return servico.cadastrar(dados.nome, dados.email, dados.senha)
 
 
@router.post(
    "/login",
    response_model=SessaoOut,
    summary="Entrar no sistema",
    responses={401: {"description": "E-mail ou senha incorretos"}},
)
def entrar(
    dados: UsuarioLogin,
    servico: Annotated[UsuarioServico, Depends(obter_usuario_servico)],
):
    """Realiza o login. No /docs, o token retornado é usado no botão Authorize."""
    sessao = servico.entrar(dados.email, dados.senha)
    return SessaoOut(
        access_token=sessao.token.valor,
        expira_em=sessao.token.expira_em,
        usuario=UsuarioOut.model_validate(sessao.usuario),
    )
 
 
@router.get(
    "/me",
    response_model=UsuarioOut,
    summary="Consultar o usuário logado",
    responses={401: {"description": "Não autenticado ou token inválido"}},
)
def quem_sou_eu(usuario: UsuarioAtual) -> UsuarioOut:
    """Devolve os dados do perfil do usuário autenticado pelo token."""
    return usuario
 
 
@router.post(
    "/esqueci-senha",
    response_model=MensagemOut,
    summary="Pedir o link para redefinir a senha",
    responses={503: {"description": "O serviço de e-mail não respondeu"}},
)
def esqueci_senha(
    dados: EsqueciSenhaIn,
    servico: Annotated[SenhaServico, Depends(obter_senha_servico)],
) -> MensagemOut:
    """Envia um link de redefinição, se o e-mail estiver cadastrado.
 
    A resposta é a MESMA exista ou não a conta: não revela quem tem cadastro.
    """
    servico.solicitar_redefinicao(dados.email)
    return MensagemOut(
        mensagem="Se o e-mail estiver cadastrado, você vai receber um link para criar uma nova senha."
    )
 
 
@router.post(
    "/redefinir-senha",
    response_model=MensagemOut,
    summary="Criar uma nova senha com o link do e-mail",
    responses={422: {"description": "Link inválido, vencido ou já usado"}},
)
def redefinir_senha(
    dados: RedefinirSenhaIn,
    servico: Annotated[SenhaServico, Depends(obter_senha_servico)],
) -> MensagemOut:
    """Troca a senha usando o token do link. Cada link funciona uma vez só."""
    servico.redefinir(dados.token, dados.nova_senha)
    return MensagemOut(mensagem="Senha alterada. Entre com a nova senha.")
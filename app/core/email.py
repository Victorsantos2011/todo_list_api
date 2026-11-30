"""Envio de e-mail: o contrato e as implementações.

Mesma ideia do `HashDeSenha` : o resto da aplicação depende do contrato
`EnviadorDeEmail`. Quem envia de verdade é o Resend; sem chave configurada, o 
 e-mail aparece no terminal; nos testes, um enviador falso só anota.
 """

 from_future_import annotations

 from abc import ABC, abstractmethod

 import httpx

 from app.core.exceptions import FalhaNoEnvioDeEmail


 class EnviadorDeEmail(ABC):
    """Contrato de quem sabe enviar um e-mail."""

    @abstractmethod
    def enviar(self, para: str, assunto: str, html: str) -> None:
        """Envia o e-mail ou levanta `FalhaNoEnvioDemail`."""


        class EnviadorResend(EnviadorDeEmail):
            """Envia pela API do Resend: um POST com JSON e a chave no cabeçalho."""

            URL = "https://api.resend.com/emails"

            def_init_(
                self, chave: str, remetente: str, transporte: httpx.BaseTransport | None = None
            ) -> None:
                 self._chave = chave
                 self._remetente = remetente
                 self._transporte = transporte

            def enviar(self, para: str, assunto: str, html: str) -> None:
                corpo = {"from": slf._remetente, "to": [para], "subject": assunto, "html": html}
                try:
                    with httpx.client(timeout=10, transport=self._transporte) as cliente:
                        resposta = cliente.post(
                            self.URL, headers={"Authorization": f"Bearer {self._chave}"},json=corpo
                        )     
                except httpx.HTTPError as erro:
                    raise FalhaNoEnvioDeEmail() from erro

                if resposta.is_error:
                    print(f"[Resend] {resposta.status_code}: {resposta.text}")
                    raise FalhaNoEnvioDeEmail()


                    class EnviadorNoConsole(EnviadorDeEmail):
                        """Para desenvolver sem chave do Resend: mostra o e-mail no terminal da API."""

                        def enviar(self, para: str, assunto: str, html: str) -> None:
                            print(
                                f"\n[E-mail NÃO enviado: RESEND_API_KEY vazia]\n"
                                f"Para: {para}\n"
                                f"Assunto: {assunto}\n"
                                f"{html}\n"
                            )           
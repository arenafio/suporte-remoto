# ARENAFIO Suporte

Cliente de acesso remoto da ARENAFIO: o RustDesk (AGPL-3.0, © Purslane Tech) com nome, ícone e
servidor da ARENAFIO. O código-fonte de cada versão publicada é este repositório, no commit da Release.

- Gerar: Actions › "ARENAFIO Suporte (Windows)" › Run workflow (branch `arenafio`).
- Baixar a última: `https://github.com/arenafio/suporte-remoto/releases/latest/download/ArenafioSuporte.exe`
- Secrets do repositório: `RENDEZVOUS_SERVER` (host do hbbs) e `RS_PUB_KEY` (chave pública do servidor).
- A marca é aplicada na build por `arenafio/marca.py`; os ícones saem de `arenafio/icones/`.
- Atualizar o RustDesk: sincronizar `master` com o upstream, fazer merge em `arenafio` e conferir
  as versões no `env` de `.github/workflows/arenafio.yml` contra `flutter-build.yml`.
- Sem assinatura de código: o Windows mostra o aviso do SmartScreen ("Mais informações › Executar assim mesmo").

<div align="center">
  <img src="docs/assets/motum_logo.webp" alt="Logo do Motum" width="112" />

  <h1>Motum DB</h1>

  <p>
    <strong>Base de dados relacional aberta em JSON com fichas técnicas automotivas verificadas por fonte, motores e plataformas.</strong>
  </p>

  <p>
    <img src="https://img.shields.io/badge/Schema-v2-7F52FF?style=flat-square" alt="Schema v2" />
    <img src="https://img.shields.io/badge/Formato-JSON-333333?style=flat-square&logo=json&logoColor=white" alt="JSON" />
    <img src="https://img.shields.io/badge/Licença-CC%20BY--NC--SA%204.0-4285F4?style=flat-square&logo=creativecommons&logoColor=white" alt="CC BY-NC-SA 4.0" />
  </p>

  <p>
    <a href="README.md">English</a> · <strong>Português (BR)</strong>
  </p>
</div>

---

## Visão Geral

O **Motum DB** é uma base de dados automotiva estruturada e verificada por fonte, criada para alimentar o aplicativo Android [Motum](https://github.com/EuFellipeLima/motum-app-android) e qualquer outro cliente que precise de especificações confiáveis no lugar de tabelas raspadas e inconsistentes.

Os registros seguem uma estrutura relacional em JSON que conecta **plataformas**, **famílias de motores**, **variantes por código de motor**, **gerações de veículos** e **versões (trims)** — evitando duplicação de dados e preservando a genealogia mecânica completa.

---

## Estrutura do Repositório

| Caminho | Finalidade |
| :--- | :--- |
| **`platforms/`** | Chassis e arquiteturas base (ex: `vw_mqb`, `vw_ab9`, `honda_cca`, `gm_4200`). |
| **`engines/`** | Famílias de motores e suas variantes específicas por código (ex: `vw_ea211` → `cwla`, `honda_r` → `r20z1`). |
| **`electric_motors/`** | Reservado para especificações de motores elétricos de tração *(em breve)*. |
| **`vehicles/`** | Catálogo principal organizado em `marca/modelo/`, com arquivos de geração e subpasta `trims/` vinculando motores e plataformas. |
| **`templates/`** | Modelos `.jsonc` comentados definindo o Schema v2 para plataformas, motores, motores elétricos, gerações e versões a combustão, híbridas e elétricas. |
| **`version.json`** | Manifesto de versão lido pelos clientes (`schema_version`, `version_code`, `download_url` e `update_summary`) para sincronizar o pacote `motum_db.zip` via GitHub Releases. |
| **`*.json` (raiz)** | Arquivos de índice (`vehicles.json`, `engines.json`, `platforms.json`, `electric_motors.json`). |

---

## Princípios de Design

* **Chaves de Tradução (i18n):** Atributos técnicos são armazenados como chaves padronizadas (ex: `"susp_indep_macpherson"`) em vez de texto fixo, permitindo que cada cliente traduza a ficha técnica para o idioma do usuário.
* **Padrão Internacional de Unidades (SI):** Todos os valores numéricos seguem o Sistema Internacional ou unidades-base absolutas (ex: **kg**, **kW**, **Nm**, **mm**, **L**, **bar**). A conversão dinâmica para formatos regionais (cv, HP, kgfm, lb-ft, psi, polegadas, km/L, mpg) fica a cargo dos clientes.
* **Verificação por Fonte:** Cada registro inclui um bloco `"sources"` referenciando documentação primária (catálogos oficiais, manuais do proprietário ou boletins técnicos).
* **Compatibilidade de Schema:** O `version.json` declara `schema_version` (atualmente **v2**), permitindo que os clientes bloqueiem atualizações incompatíveis antes do download.

---

## Repositórios Relacionados

| Repositório | Finalidade | Licença |
| :--- | :--- | :--- |
| **[motum-app-android](https://github.com/EuFellipeLima/motum-app-android)** | Cliente Android nativo | Source-available |
| **motum-db** *(este repo)* | Base de dados verificada de veículos, motores e plataformas | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) |
| **[motum-media](https://github.com/EuFellipeLima/motum-media)** | Pipeline de imagens e manifestos de fotos de veículos | Scripts: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0) · Fotos: licença individual por arquivo |

---

## Contribuições

Contribuições são bem-vindas — seja adicionando uma nova versão, mapeando uma família de motores ou corrigindo uma ficha existente:

1. Use o modelo correspondente em [`templates/`](templates/) (`.jsonc`) como base (remova os comentários ao salvar como `.json`).
2. Siga o padrão `snake_case` e as unidades do SI.
3. Informe a fonte primária no objeto `"sources"`.
4. Abra um Pull Request descrevendo a adição ou correção.

---

## Licença

O Motum DB é licenciado sob **Creative Commons Atribuição-NãoComercial-CompartilhaIgual 4.0 Internacional (CC BY-NC-SA 4.0)**.

Você pode usar, compartilhar e adaptar esta base para projetos pessoais ou não comerciais, desde que dê o devido crédito e compartilhe derivados sob a mesma licença. Consulte o arquivo [`LICENSE`](LICENSE) para os termos completos.

*Aviso: Nomes de veículos, designações de modelos e marcas registradas pertencem aos seus respectivos proprietários e são utilizados exclusivamente para fins informativos e de referência técnica.*

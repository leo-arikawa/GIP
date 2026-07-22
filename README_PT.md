# GIP — Genomic Interactive Plotting

O GIP é um programa portátil com interface gráfica para criar e editar gráficos de enriquecimento funcional de GO Terms e KEGG.

![Interface do GIP](images/gip_interface.png)

## Recursos

- Rede, gráfico de barras e dot plot para GO Terms
- Rede KEGG e gráfico de pizza das categorias
- Sincronização de cores entre a rede KEGG e a pizza
- Ajuste interativo de margens, dimensões, cores, nós e rótulos
- Detecção automática ou escolha manual do separador
- Exportação em PNG, TIFF, PDF, SVG e JPEG
- Programa em arquivo único: as rotinas GO e KEGG estão incorporadas no `GIP.py`

## Requisitos

- Python 3.10 ou superior
- Windows 10/11 recomendado
- Bibliotecas indicadas em `requirements.txt`
- Tkinter, normalmente incluído no instalador oficial do Python para Windows

## Instalação

```bash
git clone https://github.com/leo-arikawa/GIP.git
cd GIP
python -m pip install -r requirements.txt
```

## Execução

```bash
python GIP.py
```

Na interface, selecione a análise, o tipo de gráfico, a tabela de entrada e o separador.

## Arquivos de entrada

O GIP aceita arquivos `.csv` e `.txt` separados por ponto e vírgula, vírgula, tabulação, barra vertical ou outro caractere único.

### GO Terms

Colunas obrigatórias: `ID`, `Description`, `geneID`, `GeneRatio` e `pvalue`.

### KEGG

Colunas obrigatórias: `subcategory`, `Description` e `geneID`.

Há tabelas prontas para teste na pasta [`examples`](examples/).

## Documentação

- [Manual em português](docs/GIP_Manual_do_Usuario_PT.docx)
- [English user manual](docs/GIP_User_Manual_EN.docx)

## Citação e licença

Os metadados de citação estão em [`CITATION.cff`](CITATION.cff). Preencha os campos de autoria marcados antes da publicação. O programa é distribuído sob a [Licença MIT](LICENSE).

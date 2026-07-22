# GIP — Genomic Interactive Plotting

GIP is a standalone desktop application for creating and interactively editing functional-enrichment plots from GO Terms and KEGG results.

![GIP interface](images/gip_interface.png)

## Features

- GO Terms network, bar plot, and dot plot
- KEGG network and category pie chart
- Synchronized KEGG network and pie-chart colors
- Interactive margins, dimensions, colors, nodes, and labels
- Automatic or manual delimiter selection
- PNG, TIFF, PDF, SVG, and JPEG export
- Single-file application: the GO and KEGG plotting engines are embedded in `GIP.py`

## Requirements

- Python 3.10 or newer
- Windows 10/11 is recommended
- Python packages listed in `requirements.txt`
- Tkinter, normally included with the official Python installer for Windows

## Installation

```bash
git clone https://github.com/leo-arikawa/GIP.git
cd GIP
python -m pip install -r requirements.txt
```

## Run

```bash
python GIP.py
```

Then select the analysis, plot type, input table, and delimiter in the graphical interface.

## Input files

GIP accepts `.csv` and `.txt` files separated by semicolon, comma, tab, vertical bar, or another single character.

### GO Terms

Required columns:

| Column | Description |
|---|---|
| `ID` | GO term identifier |
| `Description` | GO term name |
| `geneID` | Genes separated by `/` |
| `GeneRatio` | Enriched genes divided by total genes, such as `2/100` |
| `pvalue` | Statistical significance |

### KEGG

Required columns:

| Column | Description |
|---|---|
| `subcategory` | KEGG category |
| `Description` | Pathway name |
| `geneID` | Genes separated by `/` |

Ready-to-use sample tables are available in [`examples`](examples/).

## Examples

### GO network

![GO network](images/go_network.png)

### GO bar plot

![GO bar plot](images/go_bar_plot.png)

### KEGG network

![KEGG network](images/kegg_network.png)

## Documentation

- [English user manual](docs/GIP_User_Manual_EN.docx)
- [Manual do usuário em português](docs/GIP_Manual_do_Usuario_PT.docx)
- [README em português](README_PT.md)

## Output and auxiliary files

Plots are saved only when the user selects **Save as**. Depending on the analysis, GIP may also create JSON files containing node positions, workspace state, or KEGG category colors beside the input table. These files can be retained to reproduce a customized figure.

## Citation

Citation metadata is provided in [`CITATION.cff`](CITATION.cff). Replace the marked author fields before publishing the repository.

## License

GIP is distributed under the [MIT License](LICENSE).

## Contributing

Bug reports, suggestions, and pull requests are welcome. Please use the GitHub issue tracker and include a minimal anonymized input example when reporting a plotting problem.

import subprocess
import re

# CONSTANTS
FILE_NAME_TEMPLATE = "docs/kma_pas."
FILE_EXTENSION = ".md"


def fix_headers(filepath: str):
    """Clean up markdown headers, formatting and code blocks.

    1. Adds horizontal rule and fixes main header/ID:
       <a id="kma_pas.mod.func"></a> ... #### func -> --- <a id="kma_pas_mod_func"></a> ... ### func
    2. Converts bold sections to H4:
       **Arguments**: -> #### Arguments:
    3. Removes indentation from code blocks in Examples to fix highlighting.
    """
    with open(filepath, "r") as f:
        content = f.read()

    # --- KROK 1: Hlavní nadpis, ID a oddělovač ---
    pattern_main = r'<a id="(kma_pas\.[^"]+)"></a>\n\n(#{1,6}) ([^\n]+)'

    def replacer_main(match):
        raw_path = match.group(1)  # kma_pas.module.func
        # hashes = match.group(2)  # Ignorujeme původní level
        title = match.group(3)  # func

        clean_id = raw_path.replace(".", "_")

        # Přidáme na začátek \n---\n pro oddělovací čáru
        # Pevně nastavíme ### (H3) podle požadavku
        return f'\n---\n<a id="{clean_id}"></a>\n\n### {title}'

    content = re.sub(pattern_main, replacer_main, content)

    # --- KROK 2: Podnadpisy (Arguments, Returns, Example, Notes) ---
    # Měníme **Něco**: na #### Něco:
    pattern_sub = r"\*\*(Arguments|Returns|Example|Notes)\*\*:"
    content = re.sub(pattern_sub, r"#### \1:", content)

    # --- KROK 3: Oprava odsazení kódových bloků ---
    # Najde bloky začínající 4 mezerami a ```python a končící 4 mezerami ```
    # Použijeme flagy (?ms): m=multiline (pro ^), s=dotall (tečka bere i odřádkování)
    pattern_code = r"(?ms)^(    ```python.*?^    ```)"

    def dedent_block(match):
        block = match.group(1)
        # V celém bloku nahradíme 4 mezery na začátku řádku ničím
        # (?m) zapne multiline režim jen pro tuto náhradu
        return re.sub(r"(?m)^    ", "", block)

    content = re.sub(pattern_code, dedent_block, content)

    # --- KROK 4: Oprava odkazů v TOC ---
    # Hledáme vzor: (#kma_pas.něco.něco)
    # Regex vysvětlení:
    # \(        -> doslovná otevírací závorka (začátek odkazu)
    # #kma_pas\. -> musí začínat #kma_pas. (escapovaná tečka)
    # [^)]+     -> cokoliv, co není zavírací závorka
    # \)        -> doslovná zavírací závorka
    pattern_toc = r"\(#kma_pas\.[^)]+\)"

    def fix_toc_link(match):
        # Vezmeme celý match např. "(#kma_pas.mod.func)"
        # a jednoduše nahradíme tečky za podtržítka.
        return match.group(0).replace(".", "_")

    content = re.sub(pattern_toc, fix_toc_link, content)

    with open(filepath, "w") as f:
        f.write(content)


modules = {
    "io": "kma_pas.io",
    "frequency": "kma_pas.frequency",
    "utilities": "kma_pas.utilities",
    "table": "kma_pas.table",
    "graphs": "kma_pas.graphs",
    "descriptive": "kma_pas.descriptive",
    "math": "kma_pas.math",
    "distributions": "kma_pas.distributions",
    "testing": "kma_pas.testing",
}

for name, module in modules.items():
    config = f"""loaders:
  - type: python
    search_path: [src]
    modules:
      - {module}

processors:
  - type: filter
  - type: smart

renderer:
  type: markdown
  render_toc: true
  descriptive_class_title: false
  render_module_header: true
  add_module_prefix: true
  filename: {FILE_NAME_TEMPLATE}{name}{FILE_EXTENSION}
"""

    config_file = f"pydocs-{name}.yml"
    with open(config_file, "w") as f:
        f.write(config)

    # Use the config file directly as an argument (no --config flag)
    result = subprocess.run(["poetry", "run", "pydoc-markdown", config_file])

    if result.returncode == 0:
        # Post-process to fix headers
        output_file = f"{FILE_NAME_TEMPLATE}{name}{FILE_EXTENSION}"
        fix_headers(output_file)
        print(f"✓ Generated {output_file}")
    else:
        print(f"✗ Failed to generate {FILE_NAME_TEMPLATE}{name}{FILE_EXTENSION}")

print("\nAll documentation generation complete!")

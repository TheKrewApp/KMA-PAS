import subprocess
import re

# CONSTANTS
FILE_NAME_TEMPLATE = "docs/kma_pas."
FILE_EXTENSION = ".md"


def fix_headers(filepath: str):
    """Make markdown bulletproof for GitLab.

    Strategy:
    1. Anchors: Use separate <a id="..."></a> tag BEFORE the header.
       This is more robust than <h3 id="..."> inside GitLab.
    2. Headers: Use standard markdown (### Title) for correct styling.
    3. Links: Force all TOC links to match the new underscore format.
    """
    with open(filepath, "r") as f:
        content = f.read()

    # --- KROK 1: Najdeme definice a vytvoříme mapu změn ---
    # Hledáme původní blok: <a id="..."></a> ... #### Title
    # Regex chytá ID s tečkami I podtržítky (pro jistotu)
    pattern_block = r'<a id="(kma_pas[._][^"]+)"></a>\n\n(#{1,6}) ([^\n]+)'

    # Mapa pro opravu odkazů v textu: { "staré.id": "nové_id", "staré_id": "nové_id" }
    id_map = {}

    def replacer_block(match):
        raw_id = match.group(1)  # např. kma_pas.io.load
        hashes = "###"  # Vynutíme H3
        title = match.group(3)  # např. load\_rdata

        # 1. Vyčistíme ID (vše na podtržítka)
        clean_id = raw_id.replace(".", "_")

        # 2. Uložíme si mapování pro pozdější opravu TOC
        # Zmapujeme jak tečkovanou verzi, tak už podtržítkovanou (kdyby tam byla)
        id_map[raw_id] = clean_id
        id_map[raw_id.replace(".", "_")] = clean_id

        # 3. Vyčistíme titulek (odstraníme zpětná lomítka pro hezčí čtení)
        clean_title = title.replace("\\", "")

        # 4. Konstrukce: Oddělovač -> Kotva -> Nadpis
        return f'\n---\n<a id="{clean_id}"></a>\n\n{hashes} {clean_title}'

    # Provedeme náhradu bloků
    content = re.sub(pattern_block, replacer_block, content)

    # --- KROK 2: Podnadpisy na HTML (volitelné, ale hezké) ---
    pattern_sub = r"\*\*(Arguments|Returns|Example|Notes)\*\*:"
    content = re.sub(pattern_sub, r"<h4>\1:</h4>", content)

    # --- KROK 3: Oprava kódových bloků (odsazení) ---
    pattern_code = r"(?ms)^(    ```python.*?^    ```)"

    def dedent_block(match):
        return re.sub(r"(?m)^    ", "", match.group(1))

    content = re.sub(pattern_code, dedent_block, content)

    # --- KROK 4: Oprava VŠECH odkazů v TOC ---
    # Najdeme všechny odkazy typu (#kma_pas...)
    # A pokud známe jejich ID v naší mapě, opravíme je na clean_id.

    def fix_link(match):
        full_match = match.group(0)  # (#kma_pas.neco)
        link_content = match.group(1)  # kma_pas.neco

        # Pokud máme toto ID v mapě, vrátíme opravenou verzi
        if link_content in id_map:
            return f"(#{id_map[link_content]})"

        # Pokud neznáme (např. odkaz někam jinam), necháme být,
        # ale preventivně zkusíme nahradit tečky, kdyby to byl jen překlep.
        return f"(#{link_content.replace('.', '_')})"

    # Regex hledá: (#kma_pas...něco)
    # [._] znamená že bere tečku i podtržítko
    # [^)]+ bere zbytek odkazu do zavorky
    pattern_links = r"\(#(kma_pas[._][^)]+)\)"
    content = re.sub(pattern_links, fix_link, content)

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

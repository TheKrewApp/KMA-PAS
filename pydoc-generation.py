import subprocess
import re

# CONSTANTS
FILE_NAME_TEMPLATE = "docs/kma_pas."
FILE_EXTENSION = ".md"


def fix_headers(filepath: str):
    """Convert docs to HTML-based Markdown for better GitLab compatibility.

    1. Main headers: Converts <a id="..."></a>...#### func -> <h3 id="clean_id">func</h3>
    2. Sub-headers: Converts **Arguments**: -> <h4>Arguments:</h4>
    3. Code blocks: Removes indentation for correct highlighting.
    4. TOC links: Fixes dots to underscores in links (#kma_pas.mod) -> (#kma_pas_mod)
    """
    with open(filepath, "r") as f:
        content = f.read()

    # --- KROK 1: Hlavní nadpis na HTML <h3 id="..."> ---
    # Hledáme původní kotvu a markdown nadpis
    pattern_main = r'<a id="(kma_pas\.[^"]+)"></a>\n\n(#{1,6}) ([^\n]+)'

    def replacer_main(match):
        raw_path = match.group(1)  # kma_pas.module.func
        title = match.group(3)  # func

        # ID pro HTML tag (bez teček)
        clean_id = raw_path.replace(".", "_")

        # Vracíme čisté HTML.
        # GitLab Markdown engine HTML tagy respektuje a ID se tak určitě propíše.
        # Přidáme <hr> (---) pro oddělení, pokud chceš.
        return f'\n---\n<h3 id="{clean_id}">{title}</h3>'

    content = re.sub(pattern_main, replacer_main, content)

    # --- KROK 2: Podnadpisy na HTML <h4> ---
    # Měníme **Arguments**: na <h4>Arguments:</h4>
    pattern_sub = r"\*\*(Arguments|Returns|Example|Notes)\*\*:"
    content = re.sub(pattern_sub, r"<h4>\1:</h4>", content)

    # --- KROK 3: Oprava odsazení kódových bloků (Stále potřeba) ---
    pattern_code = r"(?ms)^(    ```python.*?^    ```)"

    def dedent_block(match):
        block = match.group(1)
        return re.sub(r"(?m)^    ", "", block)

    content = re.sub(pattern_code, dedent_block, content)

    # --- KROK 4: Oprava odkazů v TOC ---
    # Musíme zajistit, aby odkazy v obsahu směřovaly na nová ID s podtržítky.
    pattern_toc = r"\(#kma_pas\.[^)]+\)"

    def fix_toc_link(match):
        # (#kma_pas.mod.func) -> (#kma_pas_mod_func)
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

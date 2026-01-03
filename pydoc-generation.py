import subprocess
import re

# CONSTANTS
FILE_NAME_TEMPLATE = "docs/kma_pas."
FILE_EXTENSION = ".md"


def fix_headers(filepath: str):
    """Replace short headers with full module path headers.

    Changes: <a id="kma_pas.module.func"></a>\n\n#### func
    To:      <a id="kma_pas.module.func"></a>\n\n#### kma_pas.module.func
    """
    with open(filepath, "r") as f:
        content = f.read()

    # Pattern: <a id="full.path"></a> followed by #### short_name
    pattern = r'<a id="(kma_pas\.[^"]+)"></a>\n\n(#{1,6}) ([^\n]+)'

    def replacer(match):
        full_path = match.group(1)
        hashes = match.group(2)
        # Replace header with full path
        return f'<a id="{full_path}"></a>\n\n{hashes} {full_path}'

    new_content = re.sub(pattern, replacer, content)

    with open(filepath, "w") as f:
        f.write(new_content)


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

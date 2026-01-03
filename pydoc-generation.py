import subprocess

# CONSTANTS
FILE_NAME_TEMPLATE = "docs/kma_pas."
FILE_EXTENSION = ".md"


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
        print(f"✓ Generated {FILE_NAME_TEMPLATE}{name}{FILE_EXTENSION}")
    else:
        print(f"✗ Failed to generate {FILE_NAME_TEMPLATE}{name}{FILE_EXTENSION}")

print("\nAll documentation generation complete!")

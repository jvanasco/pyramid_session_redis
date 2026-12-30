# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'pyramid-session-redis'
author = "Jonathan Vanasco and contributors"

# Pull the version from the source:
# ideally, you'd use setuptools_scm or something, but for now ...
import ast
from pathlib import Path

version_file = Path(__file__).parent.parent.parent / "src" / "pyramid_session_redis" / "__init__.py"
tree = ast.parse(version_file.read_text(encoding="utf-8"))

release = next(
    ast.literal_eval(node.value)
    for node in tree.body
    if isinstance(node, ast.Assign)
    and any(isinstance(t, ast.Name) and t.id == "__version__" for t in node.targets)
)
version = ".".join(release.split(".")[:2])

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = []

templates_path = ['_templates']
exclude_patterns = []


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'alabaster'
html_theme_options = {
    'description': f'Version {release}',
}
html_static_path = ['_static']



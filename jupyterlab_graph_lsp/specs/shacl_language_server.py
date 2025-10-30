# Copyright (c) 2021 Dane Freeman.
# Distributed under the terms of the Modified BSD License.


from jupyter_lsp.specs.utils import PythonModuleSpec

URL = "https://github.com/stardog-union/stardog-language-servers/"


class ShaclLanguageServer(PythonModuleSpec):
    """Supports rdf shacl serialization"""

    python_module = "jupyterlab_graph_lsp.servers.shacl"
    key = "shacl-language-server"
    languages = ["shacl"]
    args = ["--stdio"]
    spec = dict(
        display_name=key,
        mime_types=["text/turtle"],
        urls=dict(
            home=URL + "tree/master/packages/{}".format(key),
            issues=URL + "issues",
        ),
    )

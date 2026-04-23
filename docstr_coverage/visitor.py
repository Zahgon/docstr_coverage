"""This module handles traversing abstract syntax trees to check for docstrings"""
import re
import tokenize
from ast import (
    AsyncFunctionDef,
    ClassDef,
    FunctionDef,
    Module,
    NodeVisitor,
    get_docstring,
)
from typing import Optional

ACCEPTED_EXCUSE_PATTERNS = (
    re.compile(r"#\s*docstr-coverage\s*:\s*inherit(ed)?\s*"),
    re.compile(r"#\s*docstr-coverage\s*:\s*excuse(d)?\s* `.*`\s*"),
)


class DocStringCoverageVisitor(NodeVisitor):
    """Class to visit nodes, determine whether a node requires a docstring,
    and to check for the existence of a docstring"""

    def __init__(self, filename):
        self.filename = filename
        with open(filename, "rb") as file:
            self.tokens = list(tokenize.tokenize(file.readline))
        self.symbol_count = 0
        self.tree = []

    def visit_Module(self, node: Module):
        """Upon visiting a module, initialize :attr:`DocStringCoverageVisitor.tree`
        with module-wide node info."""
        pass

    def visit_ClassDef(self, node: ClassDef):
        """Collect information regarding class declaration nodes"""
        pass

    def visit_FunctionDef(self, node: FunctionDef):
        """Collect information regarding function/method declaration nodes"""
        pass

    def visit_AsyncFunctionDef(self, node: AsyncFunctionDef):
        """Collect information regarding async function/method declaration nodes"""
        pass

    def _visit_helper(self, node):
        """Helper method to update :attr:`DocStringCoverageVisitor.tree` with pertinent
        documentation information for `node`, then ensure all child nodes are
        also visited"""
        pass

    def _has_doc_or_excuse(self, node):
        """Evaluates if the passed node has a corresponding docstring
        or if there is an excuse comment"""
        pass

    @staticmethod
    def _is_excuse_token(token):
        """Evaluates whether the given `tokenize.token` represents a valid excuse comment"""
        pass

    @staticmethod
    def _is_skip_token(token):
        """Evaluates, for the given tokenize.token,
        if said token is expected between a node start and an excuse token"""
        pass

    def _has_excuse(self, node):
        """Iterates through the tokenize tokens above the passed node to evaluate whether a
        doc-missing excuse has been placed (right) above this nodes begin"""
        pass

    @staticmethod
    def _has_docstring(node):
        """Uses ast to check if the passed node contains a non-empty docstring"""
        pass

    @staticmethod
    def _relevant_decorator(node) -> Optional[str]:
        pass

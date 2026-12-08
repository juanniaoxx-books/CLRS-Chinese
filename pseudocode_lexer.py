"""CLRS 伪代码的 Pygments 词法分析器。

CLRS 的伪代码不是任何真实语言：关键字小写，算法名大写并带连字符，
注释用 ``//``，赋值/比较用数学符号。这里按行做浅层词法分析，
交给 Pygments 上色，既保留可读性，又避免把伪代码误判成 C/Java。
"""
from pygments.lexer import RegexLexer, words
from pygments.token import (
    Comment,
    Keyword,
    Name,
    Number,
    Operator,
    Punctuation,
    String,
    Text,
)


class CLRSPseudocodeLexer(RegexLexer):
    name = "CLRS Pseudocode"
    aliases = ["pseudocode", "clrs"]
    filenames = ["*.pseudo", "*.clrs"]
    mimetypes = ["text/x-clrs-pseudocode"]

    tokens = {
        "root": [
            (r"\s+", Text),
            (r"//.*$", Comment.Single),
            (r'"[^"]*"', String),
            (
                words(
                    (
                        "for", "to", "downto", "while", "do", "if", "then",
                        "else", "elseif", "return", "and", "or", "not",
                        "error", "repeat", "until", "break", "continue",
                        "in", "is", "nil", "true", "false", "NIL", "TRUE",
                        "FALSE", "by",
                    ),
                    prefix=r"\b",
                    suffix=r"\b",
                ),
                Keyword,
            ),
            (r"\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+\b", Name.Function),
            (r"\b\d+(?:\.\d+)?\b", Number),
            (r"[+\-−*/=<>≤≥≠←→∈∉⊆⊂⊇⊃∪∩∞∑∏ΘΩπλαβγδεζηθικμνξρστυφχψω]", Operator),
            (r"[\[\](){},;:]", Punctuation),
            (r"[A-Za-z_][A-Za-z0-9_']*", Name.Variable),
        ]
    }

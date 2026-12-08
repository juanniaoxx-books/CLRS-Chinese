"""MkDocs hook：注册 CLRS 伪代码 lexer。"""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from pygments.lexers import LEXERS, _lexer_cache  # noqa: E402

from pseudocode_lexer import CLRSPseudocodeLexer  # noqa: E402

_lexer_cache[CLRSPseudocodeLexer.name] = CLRSPseudocodeLexer
LEXERS["clrs"] = (
    "pseudocode_lexer",
    CLRSPseudocodeLexer.name,
    tuple(CLRSPseudocodeLexer.aliases),
    tuple(CLRSPseudocodeLexer.filenames),
    tuple(CLRSPseudocodeLexer.mimetypes),
)

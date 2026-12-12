"""Render the elementary TeX used in registry math fences as native MathML."""

from html import escape
import re


TOKEN = re.compile(r"\\[A-Za-z]+|\\.|\d+(?:\.\d+)?|[A-Za-z]|[^\s]")
SYMBOLS = dict(zip(
    "infty le ge to longrightarrow Longleftrightarrow iff in cap nmid ll asymp "
    "equiv cdot times ldots lfloor rfloor alpha beta gamma delta Delta mu epsilon eta "
    "ell varphi pi kappa rho tau sum prod int Re".split(),
    "∞ ≤ ≥ → → ⇔ ⇔ ∈ ∩ ∤ ≪ ≍ ≡ ⋅ × … ⌊ ⌋ α β γ δ Δ μ ε η ℓ φ π κ ρ τ ∑ ∏ ∫ ℜ".split(),
    strict=True,
))
SYMBOLS.update(varepsilon="ε")
FUNCTIONS = {"log", "ln", "lim", "limsup", "liminf", "max", "min", "cos", "exp", "bmod"}
SPACES = {r"\,": "0.17em", r"\;": "0.28em", r"\ ": "0.33em", r"\quad": "1em", r"\qquad": "2em"}
SIZES = {r"\left", r"\right", r"\big", r"\bigl", r"\bigr"}


def atom(token):
    tag = "mn" if token[0].isdigit() else "mi" if token.isalpha() else "mo"
    return f"<{tag}>{escape(token)}</{tag}>"


class Formula:
    def __init__(self, source):
        self.tokens = iter(TOKEN.findall(source))
        self.next = next(self.tokens, None)

    def take(self):
        current = self.next
        if current is None:
            raise ValueError("missing math token")
        self.next = next(self.tokens, None)
        return current

    def group(self):
        items = []
        while self.next not in (None, "}"):
            base = self.argument()
            scripts = {}
            while self.next in ("_", "^"):
                slot = self.take()
                if slot in scripts:
                    raise ValueError("repeated math script")
                scripts[slot] = self.argument()
            if scripts:
                tag = {("_",): "msub", ("^",): "msup", ("^", "_"): "msubsup"}[tuple(sorted(scripts))]
                base = f'<{tag}>{base}{scripts.get("_", "")}{scripts.get("^", "")}</{tag}>'
            items.append(base)
        return "<mrow>" + "".join(items) + "</mrow>"

    def argument(self):
        token = self.take()
        while token in SIZES:
            token = self.take()
        if token == "{":
            inner = self.group()
            if self.take() != "}":
                raise ValueError("unbalanced math group")
            return inner
        if token == r"\frac":
            return f"<mfrac>{self.argument()}{self.argument()}</mfrac>"
        if token == r"\sqrt":
            return f"<msqrt>{self.argument()}</msqrt>"
        if token == r"\mathbb":
            return f'<mstyle mathvariant="double-struck">{self.argument()}</mstyle>'
        if token == r"\pmod":
            return f"<mrow><mo>(</mo><mo>mod</mo>{self.argument()}<mo>)</mo></mrow>"
        if token in SPACES:
            return f'<mspace width="{SPACES[token]}"/>'
        if token[1:] in FUNCTIONS:
            return f"<mo>{token[1:]}</mo>"
        if token[1:] in SYMBOLS:
            return atom(SYMBOLS[token[1:]])
        if token in (r"\#", r"\{", r"\}", r"\|"):
            return atom(token[1:])
        if token.startswith("\\"):
            raise ValueError(f"unsupported math command {token}")
        return atom(token)


def render_formula(source, *, display=True):
    try:
        formula = Formula(source)
        math = formula.group()
        if formula.next is not None:
            raise ValueError("unbalanced math group")
    except ValueError:
        if display:
            return f'<pre aria-label="Formula source"><code>{escape(source)}</code></pre>'
        return f"<code>{escape(source)}</code>"
    if display:
        return f'<div class="mathblock" role="region" aria-label="Displayed equation" tabindex="0"><math display="block">{math}</math></div>'
    return f"<math>{math}</math>"

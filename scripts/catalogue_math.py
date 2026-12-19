"""Render the elementary TeX used in registry math fences as native MathML."""

from html import escape, unescape
import re


TOKEN = re.compile(r"\x01\d+\x02|\\[A-Za-z]+|\\.|\d+(?:\.\d+)?|[A-Za-z]|[^\s]")
SYMBOLS = dict(zip(
    "infty le ge to longrightarrow Longleftrightarrow iff in cap nmid ll asymp "
    "equiv cdot times ldots lfloor rfloor alpha beta gamma delta Delta mu epsilon eta "
    "ell varphi pi kappa rho tau sum prod int Re".split(),
    "∞ ≤ ≥ → → ⇔ ⇔ ∈ ∩ ∤ ≪ ≍ ≡ ⋅ × … ⌊ ⌋ α β γ δ Δ μ ε η ℓ φ π κ ρ τ ∑ ∏ ∫ ℜ".split(),
    strict=True,
))
SYMBOLS.update(varepsilon="ε")
# Further letters and relations met in note titles and Lean docstrings. A formula that rendered before renders
# exactly as before; these only let more formulas render instead of falling back to their source.
SYMBOLS.update(zip(
    "Gamma Theta Lambda Xi Pi Sigma Phi Psi Omega zeta theta iota lambda nu xi sigma upsilon phi chi psi omega "
    "vartheta varrho varsigma partial nabla leq geq ne neq sim simeq approx cong pm mp mid parallel subset "
    "subseteq supset supseteq cup setminus notin ni emptyset varnothing forall exists neg land lor oplus otimes "
    "circ star prime cdots dots vdots lceil rceil langle rangle vert lvert rvert Vert lVert rVert mapsto "
    "rightarrow leftarrow Rightarrow Leftarrow leftrightarrow Leftrightarrow implies gg prec succ preceq "
    "succeq perp triangle wedge vee bigcup bigcap lt gt".split(),
    "Γ Θ Λ Ξ Π Σ Φ Ψ Ω ζ θ ι λ ν ξ σ υ ϕ χ ψ ω ϑ ϱ ς ∂ ∇ ≤ ≥ ≠ ≠ ∼ ≃ ≈ ≅ ± ∓ ∣ ∥ ⊂ ⊆ ⊃ ⊇ ∪ ∖ ∉ ∋ ∅ ∅ ∀ ∃ ¬ "
    "∧ ∨ ⊕ ⊗ ∘ ⋆ ′ ⋯ … ⋮ ⌈ ⌉ ⟨ ⟩ | | | ‖ ‖ ‖ ↦ → ← ⇒ ⇐ ↔ ⇔ ⟹ ≫ ≺ ≻ ⪯ ⪰ ⊥ △ ∧ ∨ ⋃ ⋂ < >".split(),
    strict=True,
))
FUNCTIONS = {"log", "ln", "lim", "limsup", "liminf", "max", "min", "cos", "exp", "bmod",
             "sin", "tan", "gcd", "lcm", "deg", "det", "dim", "inf", "sup", "arg", "Pr", "mod", "ord"}
SPACES = {r"\,": "0.17em", r"\;": "0.28em", r"\ ": "0.33em", r"\quad": "1em", r"\qquad": "2em",
          r"\:": "0.22em", r"\!": "0em"}
SIZES = {r"\left", r"\right", r"\big", r"\bigl", r"\bigr", r"\Big", r"\Bigl", r"\Bigr", r"\displaystyle"}
# Upright words: \text{…}, \mathrm{…}, \operatorname{…} and {\rm …}. They are cut out before tokenizing so that
# their spaces survive, and stand in the token stream as one placeholder each.
WORDS = re.compile(r"\\(?:text|textrm|mathrm|operatorname|mathsf|textit)\s*\{([^{}]*)\}|\{\\rm\s+([^{}]*)\}")
FONTS = {r"\mathbf": "bold", r"\boldsymbol": "bold", r"\mathcal": "script", r"\mathscr": "script",
         r"\mathfrak": "fraktur", r"\mathit": "italic"}
ACCENTS = {r"\bar": "¯", r"\overline": "¯", r"\hat": "^", r"\widehat": "^", r"\tilde": "~", r"\widetilde": "~",
           r"\dot": "˙", r"\vec": "→"}


def atom(token):
    tag = "mn" if token[0].isdigit() else "mi" if token.isalpha() else "mo"
    return f"<{tag}>{escape(token)}</{tag}>"


class Formula:
    def __init__(self, source):
        self.words = []

        def cut(match):
            self.words.append(match[1] if match[1] is not None else match[2])
            return f" \x01{len(self.words) - 1}\x02 "

        self.tokens = iter(TOKEN.findall(WORDS.sub(cut, source)))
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
            if self.next == "[":
                self.take()
                index = []
                while self.next not in (None, "]"):
                    index.append(self.argument())
                if self.take() != "]":
                    raise ValueError("unbalanced root index")
                return f"<mroot>{self.argument()}<mrow>{''.join(index)}</mrow></mroot>"
            return f"<msqrt>{self.argument()}</msqrt>"
        if token.startswith("\x01"):
            word = self.words[int(token[1:-1])]
            return f'<mtext>{escape(word)}</mtext>' if " " in word.strip() else f'<mi mathvariant="normal">{escape(word.strip())}</mi>'
        if token in FONTS:
            return f'<mstyle mathvariant="{FONTS[token]}">{self.argument()}</mstyle>'
        if token in ACCENTS:
            return f'<mover accent="true">{self.argument()}<mo>{ACCENTS[token]}</mo></mover>'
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


def tex_plain(source):
    """A readable plain-text reading of a formula the converter cannot render: commands become their symbols,
    fractions become a/b and grouping braces go, so no TeX source reaches the page."""
    text = WORDS.sub(lambda m: m[1] if m[1] is not None else m[2], source)
    for _ in range(4):
        text = re.sub(r"\\[dt]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"(\1)/(\2)", text)
        text = re.sub(r"\\sqrt\s*\[([^\]]*)\]\s*\{([^{}]*)\}", r"(\2)^(1/\1)", text)
        text = re.sub(r"\\sqrt\s*\{([^{}]*)\}", r"√(\1)", text)
        text = re.sub(r"\\(?:bar|overline)\s*\{([^{}]*)\}", lambda m: "".join(c + "\u0305" for c in m[1]), text)
    def command(match):
        name = match[1]
        if name in SYMBOLS:
            return SYMBOLS[name]
        if name in FUNCTIONS:
            return name + " "
        return ""
    text = re.sub(r"\\([A-Za-z]+)\s?", command, text)
    text = re.sub(r"\\([{}|#%&$_,;:! ])", lambda m: m[1] if m[1] in "{}|#%&$_" else " ", text)
    text = re.sub(r"(?<![_^])\{([^{}]*)\}", r"\1", text)
    text = text.replace("\\", " ")
    return " ".join(text.split())


INLINE = re.compile(r"(?<![\\$])\$([^$\n]+)\$|\\\((.+?)\\\)")


def inline_math(text):
    """Escape text and render its $…$ and \\(…\\) spans: as MathML when the converter can, otherwise as plain
    text. Never returns TeX source."""
    out, cursor = [], 0
    for match in INLINE.finditer(text):
        out.append(escape(text[cursor:match.start()]))
        source = match[1] if match[1] is not None else match[2]
        rendered = render_formula(source, display=False)
        out.append(rendered if rendered.startswith("<math") else escape(tex_plain(source)))
        cursor = match.end()
    out.append(escape(text[cursor:]))
    return "".join(out)


def plain_math(text):
    """The text of a heading or title with every formula read as plain text, for <title> and other places that
    cannot hold MathML."""
    return INLINE.sub(lambda m: tex_plain(m[1] if m[1] is not None else m[2]), text)


HIDDEN = re.compile(r"<(script|style|pre|code|math|kbd|samp)\b[\s\S]*?</\1>", re.I)
TAG = re.compile(r"<[^>]+>")
TEX_SOURCE = re.compile(r"\\(?:[A-Za-z]{2,}|[{}()\[\],;!])|\$\$|\$[^$\s<>][^$<>\n]{0,300}?\$")


def visible_text(html_text):
    """The text a reader sees: tags dropped, and code, preformatted text, scripts and MathML left out."""
    return unescape(TAG.sub(" ", HIDDEN.sub(" ", html_text)))


def tex_source(html_text):
    """The TeX source fragments (backslash commands, $…$, $$) visible in rendered HTML."""
    return [m[0] for m in TEX_SOURCE.finditer(visible_text(html_text))]

# PL/0 Compiler Front End (Lexilyzer & Recursive-Descent Parser)

Archive of our **Rollins College (Fall 2021, CMS 395 Compilers)** group project (forked from [`gebe678/Compilers`](https://github.com/gebe678/Compilers)), implementing a Python lexical analyzer (`Lexilyzer`) and recursive-descent syntax analyzer (`parser.py`) for Niklaus Wirth's PL/0 teaching language.

## Components

- **Lexical Analyzer (`Lexical Analyzer/lexilyzer.py`, `Parser/lexilyzer.py`):** Tokenizes PL/0 source code into numeric token codes (identifiers, numeric literals, reserved keywords, relational and arithmetic operators, delimiters) and hashes identifiers into the symbol table.
- **Recursive-Descent Parser (`Parser/parser.py`):** Implements one recursive function per PL/0 grammar rule (`block`, `const`, `var`, `procedure`, `statement`, `condition`, `expression`, `term`, `factor`) over the token stream produced by `Lexilyzer`.
- **Sample Program (`Parser/test.pl0`):** Classic PL/0 program defining `multiply`, `divide`, and `gcd` procedures.

## Quick Start

Requires Python 3.10+ (standard library only):

```bash
# Run the lexer + recursive-descent parser on Parser/test.pl0
cd Parser
python3 parser.py

# Run the automated test suite from the repository root
python3 -m unittest discover -s tests -v
```

## Attribution

Developed as a Rollins College CMS 395 Compilers group project (forked from `gebe678/Compilers`). Upstream files and team contributions retain their original authorship.

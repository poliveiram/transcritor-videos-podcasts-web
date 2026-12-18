"""
Nome antigo do script, mantido só para não quebrar comandos já salvos. Use transcrever.py.
Este atalho será removido na versão 1.0.0.
"""

import sys

from transcrever import main

if __name__ == "__main__":
    print("Aviso: o script agora se chama transcrever.py (ex.: python transcrever.py \"LINK\").", file=sys.stderr)
    main()

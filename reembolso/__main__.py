"""`python3 -m reembolso` → cli.main() (plan §2; versão: plan DT-001, §7)."""

import sys

if sys.version_info < (3, 9):
    sys.stderr.write("erro: requer Python 3.9 ou superior\n")
    sys.exit(1)

from reembolso.cli import main  # noqa: E402  (depois da checagem de versão)

sys.exit(main())

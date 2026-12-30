"""
Showcase: Italian SdI Rejection Triage — Non-executable portfolio preview.
All rights reserved. Full triage engine is stored in a private repository.
"""

from dataclasses import dataclass

@dataclass(frozen=True)
class SdiRejectionNotice:
    identificativo_sdi: str
    nome_file: str
    data_ora_ricezione: str
    codice_errore: str
    descrizione_errore: str

def normalize_sdi_code(raw_code: str) -> str:
    """Example helper kept visible to show coding style."""
    digits = "".join(ch for ch in raw_code.strip() if ch.isdigit())
    return digits.zfill(5)

def classify_and_prioritize(notices: list[SdiRejectionNotice]) -> None:
    """Core DuckDB SQL rule engine omitted from public preview."""
    raise NotImplementedError(
        "Private module: full SdI rejection triage rules are kept in a private repository."
    )

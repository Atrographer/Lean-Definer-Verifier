from __future__ import annotations
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Set, Optional, Any, Iterator
from collections import defaultdict
from pathlib import Path
import json
import sys
import re


@dataclass
class EmpSymbol:
    id: str
    order_key: str
    symbol: str
    notations: List[str] = field(default_factory=list)
    keywords: List[str] = field(default_factory=list)
    signature: str = ""
    key_patterns: List[str] = field(default_factory=list)
    key_equations: List[str] = field(default_factory=list)
    notes: str = ""

    def __post_init__(self):
        self._norm_notations = {n.lower().strip() for n in self.notations if n.strip()}
        self._norm_notations.add(self.symbol.lower().strip())
        self._norm_keywords = {k.lower().strip() for k in self.keywords if k.strip()}
        self._norm_equations = {self._normalize_eq(eq) for eq in self.key_equations}

    @staticmethod
    def _normalize_eq(eq: str) -> str:
        eq = eq.lower().strip()
        eq = re.sub(r"\s+", "", eq)
        eq = (eq.replace("→", "->").replace("⇒", "=>")
                .replace("↔", "<->").replace("·", "*").replace("×", "*"))
        return eq

    @classmethod
    def from_dict(cls, d: Dict[str, Any]) -> "EmpSymbol":
        required = {"id", "order_key", "symbol"}
        missing = required - d.keys()
        if missing:
            raise ValueError(f"Missing required fields: {sorted(missing)}")
        return cls(
            id=str(d["id"]).strip(),
            order_key=str(d["order_key"]).strip(),
            symbol=str(d["symbol"]).strip(),
            notations=[str(x) for x in d.get("notations", [])],
            keywords=[str(x) for x in d.get("keywords", [])],
            signature=str(d.get("signature", "")),
            key_patterns=[str(x) for x in d.get("key_patterns", [])],
            key_equations=[str(x) for x in d.get("key_equations", [])],
            notes=str(d.get("notes", "")),
        )


class EmpLibrary:
    def __init__(self):
        self.symbols: List[EmpSymbol] = []
        self.by_id: Dict[str, EmpSymbol] = {}
        self.keyword_index: Dict[str, List[EmpSymbol]] = defaultdict(list)
        self.notation_index: Dict[str, List[EmpSymbol]] = defaultdict(list)

    def add(self, symbol: EmpSymbol) -> None:
        if symbol.id in self.by_id:
            raise ValueError(f"Duplicate id: {symbol.id}")
        self.symbols.append(symbol)
        self.by_id[symbol.id] = symbol
        for kw in symbol._norm_keywords:
            self.keyword_index[kw].append(symbol)
        for nt in symbol._norm_notations:
            self.notation_index[nt].append(symbol)

    def sort(self) -> None:
        self.symbols.sort(key=lambda s: s.order_key)

    def load_jsonl(
        self,
        path: str | Path,
        *,
        skip_errors: bool = False,
        encoding: str = "utf-8",
    ) -> "EmpLibrary":
        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(path)

        self.symbols.clear()
        self.by_id.clear()
        self.keyword_index.clear()
        self.notation_index.clear()

        loaded = 0
        with path.open(encoding=encoding) as f:
            for lineno, line in enumerate(f, 1):
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                try:
                    raw = json.loads(line)
                    sym = EmpSymbol.from_dict(raw)
                    self.add(sym)
                    loaded += 1
                except Exception as e:
                    msg = f"Line {lineno}: {e}"
                    if skip_errors:
                        print(f"[EmpLibrary] skip {msg}", file=sys.stderr)
                    else:
                        raise ValueError(f"Failed loading {path} — {msg}") from e

        self.sort()
        print(f"[EmpLibrary] Loaded {loaded} symbols from {path}")
        return self

    def __len__(self) -> int:
        return len(self.symbols)

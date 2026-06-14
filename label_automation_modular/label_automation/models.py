from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Optional


@dataclass
class MercuryTask:
    mercury: str


@dataclass
class PcdInfo:
    mercury: str
    product_name: Optional[str] = None
    printer_category: Optional[str] = None
    country_variant: Optional[str] = None
    jan: Optional[str] = None
    upc: Optional[str] = None
    battery: Optional[bool] = None
    wifi: Optional[bool] = None
    destination: Optional[str] = None
    feature: Optional[str] = None
    format_no: Optional[str] = None
    qx_part_no: Optional[str] = None
    label_rev: Optional[str] = None

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class LabelDecision:
    mercury: str
    format_no: Optional[str] = None
    qx_part_no: Optional[str] = None
    label_rev: Optional[str] = None
    approval_required: Optional[bool] = None
    status: str = 'OK'
    note: str = ''

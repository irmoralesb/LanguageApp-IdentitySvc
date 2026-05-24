from dataclasses import dataclass
from uuid import UUID


@dataclass
class ServiceModel:
    id: UUID | None
    name: str
    description: str | None
    is_active: bool
    url: str | None
    port: int | None
    language_code: str | None = None
    module_key: str | None = None
    display_order: int | None = None

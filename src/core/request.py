from dataclasses import dataclass, field
from uuid import uuid4


@dataclass(frozen=True)
class CortanaRequest:
    """
    CortanaRequest : .ساختار استاندارد و اعتبارسنجی درخواست‌ها همراه با شناسه یکتا
    """

    message: str
    source: str = "user"
    request_id: str = field(default_factory=lambda: str(uuid4()))

    def __post_init__(self):

        if not isinstance(self.message, str):
            raise TypeError("Message must be a string.")

        if not self.message.strip():
            raise ValueError("Message cannot be empty.")

        if not isinstance(self.source, str):
            raise TypeError("Source must be a string.")

        if not self.source.strip():
            raise ValueError("Source cannot be empty.")
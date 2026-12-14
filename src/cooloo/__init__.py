"""cooloo: Python API and launcher for the bundled GUI+CLI client."""
from .client import MAX_MESSAGE_BYTES, Client, CoolooError, Message, MessageStream, SendOutcomeUnknown, SentResult

__version__ = "0.1.15"
__all__ = ["MAX_MESSAGE_BYTES", "Client", "CoolooError", "Message", "MessageStream", "SendOutcomeUnknown", "SentResult"]

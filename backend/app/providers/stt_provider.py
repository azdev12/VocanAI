from abc import ABC
from abc import abstractmethod

# Base Class, Inherited by all STT Providers. Defines the interface for all STT Providers to implement.
class STTProvider(ABC):

    @abstractmethod
    def transcribe(
        self,
        audio_bytes: bytes,
    ) -> dict:
        pass
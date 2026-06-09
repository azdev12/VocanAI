from abc import ABC
from abc import abstractmethod

# Base Class, Inherited by all TTS Providers. Defines the interface for all TTS Providers to implement.
class TTSProvider(ABC):

    @abstractmethod
    def synthesize(
        self,
        text: str,
        voice: str | None,
    ) -> bytes:
        pass
from abc import ABC, abstractmethod


class BaseEngine(ABC):
    """Common interface implemented by browser automation engines."""

    @abstractmethod
    def fetch_page(self, url: str) -> str:
        """Return the rendered HTML for a URL."""

    @abstractmethod
    def close(self) -> None:
        """Release browser resources."""

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()

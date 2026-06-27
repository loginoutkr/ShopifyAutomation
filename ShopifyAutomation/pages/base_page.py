from pathlib import Path
from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def wait_for_page(self) -> None:
        raise NotImplementedError("Subclasses must implement wait_for_page()")

    def screenshot(self, name: str) -> Path:
        artifact_dir = Path("artifacts")
        artifact_dir.mkdir(exist_ok=True)
        path = artifact_dir / f"{name}.png"
        self.page.screenshot(path=str(path), full_page=True)
        return path

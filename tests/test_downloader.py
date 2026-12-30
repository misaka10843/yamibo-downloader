import unittest
from unittest.mock import MagicMock, patch

import downloader


class TestDownloaderNullResponse(unittest.TestCase):
    def test_downloader_handles_none_response_without_attribute_error(self):
        items = [{"title": "测试漫画", "episode": "01", "id": "523553"}]
        with (
            patch.object(downloader.request, "get", return_value=None) as mock_get,
            patch.object(downloader.log, "error") as mock_log_error,
            patch.object(downloader.console, "print") as mock_print,
        ):
            downloader.downloader(items)

        mock_get.assert_called_once_with(
            "https://bbs.yamibo.com/api/mobile/index.php?module=viewthread&tid=523553"
        )
        mock_log_error.assert_called_once()
        mock_print.assert_called()

    def test_downloader_handles_none_response_after_bbs_intercept_retry(self):
        items = [{"title": "测试漫画", "episode": "02", "id": "523554"}]
        intercepted = MagicMock()
        intercepted.text = '<div id="messagetext" class="alert_info">拦截</div>'
        intercepted.content = intercepted.text.encode("utf-8")

        with (
            patch.object(downloader.request, "get", side_effect=[intercepted, None]) as mock_get,
            patch.object(downloader.time, "sleep") as mock_sleep,
            patch.object(downloader.log, "error") as mock_log_error,
            patch.object(downloader.console, "print") as mock_print,
        ):
            downloader.downloader(items)

        self.assertEqual(mock_get.call_count, 2)
        mock_sleep.assert_called_once_with(10)
        mock_log_error.assert_called_once()
        mock_print.assert_called()


if __name__ == "__main__":
    unittest.main()

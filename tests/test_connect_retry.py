"""Startup MQTT connect retry (broker may not be listening yet after a reboot)."""

from unittest.mock import MagicMock, patch

from heathrow_noise.__main__ import _connect_until_ready


def test_retries_until_broker_accepts():
    publisher = MagicMock()
    publisher.connect.side_effect = [False, False, True]
    with patch("heathrow_noise.__main__.time.sleep") as sleep:
        _connect_until_ready(publisher, retry_seconds=7)
    assert publisher.connect.call_count == 3
    assert sleep.call_count == 2
    sleep.assert_called_with(7)


def test_no_wait_when_first_connect_succeeds():
    publisher = MagicMock()
    publisher.connect.return_value = True
    with patch("heathrow_noise.__main__.time.sleep") as sleep:
        _connect_until_ready(publisher)
    publisher.connect.assert_called_once()
    sleep.assert_not_called()

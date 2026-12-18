from types import SimpleNamespace
from unittest.mock import patch

import pytest
import requests

from pulpito.controllers.proxy import PADDLES_REQUEST_TIMEOUT, ProxyController


@pytest.mark.parametrize(
    ("method", "path"),
    [
        ("branches", "/runs/branch/"),
        ("machine_types", "/nodes/machine_types/"),
        ("suites", "/runs/suite/"),
    ],
)
def test_proxy_requests_have_timeout(method, path):
    with patch("pulpito.controllers.proxy.conf", SimpleNamespace(
        paddles_address="http://paddles.example"
    )), patch("pulpito.controllers.proxy.requests.get") as get:
        get.return_value.json.return_value = ["result"]
        result = getattr(ProxyController("proxy"), method)()

    assert result == ["result"]
    get.assert_called_once_with(
        "http://paddles.example" + path, timeout=PADDLES_REQUEST_TIMEOUT
    )
    get.return_value.raise_for_status.assert_called_once_with()


def test_proxy_propagates_timeout():
    with patch("pulpito.controllers.proxy.conf", SimpleNamespace(
        paddles_address="http://paddles.example"
    )), patch("pulpito.controllers.proxy.requests.get", side_effect=requests.Timeout):
        with pytest.raises(requests.Timeout):
            ProxyController("proxy").branches()

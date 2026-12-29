"""Guards against running rx_ros against an Rx_API package version it hasn't been validated against."""
from .testing import get_installed_rx_api_version

SUPPORTED_RX_API_VERSION = "0.9.0"


def test_installed_rx_api_version_matches_pin():
    installed = get_installed_rx_api_version()
    assert installed == SUPPORTED_RX_API_VERSION, (
        f"Rx_API package version {installed} is installed, but rx_ros has only been "
        f"validated against Rx_API {SUPPORTED_RX_API_VERSION}. If Rx_API "
        f"was intentionally upgraded: re-run rx_ros's test suite against "
        f"it, then bump SUPPORTED_RX_API_VERSION in rx_ros/tests/test_rx_api_version_compat.py."
    )

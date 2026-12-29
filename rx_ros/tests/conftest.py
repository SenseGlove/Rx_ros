"""
Shared pytest fixtures for rx_ros's Rx_API-adapter tests.
"""
import pytest

from Rx_API import Rx_main

from rx_ros.main.rx_manager import RxManager
from .testing import sim_device


@pytest.fixture
def sim_device_id():
    with sim_device(Rx_main) as device_id:
        yield device_id


@pytest.fixture
def sim_device_id_pro():
    """Device created via Rx_API.Rx_Pro, so it's an Rx_Device_Pro (required for
    get_percentage_bents_proximal/distal to exist for that device_id)."""
    from Rx_API.Rx_Pro import Rx_main as rx_pro_main
    with sim_device(rx_pro_main) as device_id:
        yield device_id


class _StubRxManager(RxManager):
    """Stand-in for RxManager that skips Node.__init__. Defaults to the public (non-Pro) Rx_main."""

    def __init__(self, rx_main=Rx_main, use_Rx_Pro: bool = False):
        self._Rx_Main = rx_main
        self._use_Rx_Pro = use_Rx_Pro

    def get_clock(self):
        from rclpy.clock import Clock
        return Clock()


@pytest.fixture
def stub_rx_manager():
    return _StubRxManager()


@pytest.fixture
def stub_rx_pro_manager():
    """Stand-in for RxManager configured as if use_Rx_Pro=True."""
    from Rx_API.Rx_Pro import Rx_main as rx_pro_main
    return _StubRxManager(rx_main=rx_pro_main, use_Rx_Pro=True)

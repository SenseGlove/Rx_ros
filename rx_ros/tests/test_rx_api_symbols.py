"""Smoke test: the Rx_API symbols rx_ros's code actually uses must still exist."""
import pytest


def _rx_api_installed() -> bool:
    try:
        import Rx_API  # noqa: F401
        return True
    except ImportError:
        return False


@pytest.mark.skipif(not _rx_api_installed(), reason="Rx_API not installed (see README for setup)")
def test_rx_api_symbols_importable():
    from Rx_API import Rx_main, Rx_types as Rx_T
    from Rx_API import Rx_simulator as Rx_sim
    from Rx_API import Rx_callback_manager as Rx_cb
    from Rx_API import Rx_timer  # noqa: F401

    # Everything rx_manager.py calls on the module directly.
    for symbol in ("init", "exit", "get_device_info", "set_filter", "get_COM_type",
                   "nr_of_fingers_force", "subscr_rx_data_callback", "get_exo_angles_rad",
                   "get_fingertips_pos_rot", "get_fingertip_distances",
                   "get_thumb_to_finger_joint_distances", "get_percentage_bents",
                   "get_forces_sensed", "set_force_goals", "get_handedness"):
        assert hasattr(Rx_main, symbol), f"Rx_main.{symbol} is missing (rx_manager.py calls it)"

    # Enums/structs rx_manager.py and testing.py construct.
    for symbol in ("Config", "Hand", "Mode", "Simulation_Mode", "Filter_type"):
        assert hasattr(Rx_T, symbol), f"Rx_types.{symbol} is missing (rx_manager.py/testing.py use it)"

    # Sim-only pose injection, used by the adapter tests to drive a known pose.
    for symbol in ("set_angles_rad", "set_mode"):
        assert hasattr(Rx_sim, symbol), f"Rx_simulator.{symbol} is missing (rx_manager.py calls it)"

    # testing.py's sim_device teardown reaches into these directly.
    assert hasattr(Rx_cb, "_high_freq_timer_id"), (
        "Rx_callback_manager._high_freq_timer_id is missing (testing.py's sim_device teardown uses it)"
    )
    assert hasattr(Rx_timer, "stop_timer"), "Rx_timer.stop_timer is missing (testing.py's sim_device teardown calls it)"


@pytest.mark.skipif(not _rx_api_installed(), reason="Rx_API not installed (see README for setup)")
def test_rx_pro_symbols_importable():
    """use_Rx_Pro=True path (rx_manager.py) needs the licensed Rx_Pro submodule's extra getters."""
    try:
        from Rx_API.Rx_Pro import Rx_main as rx_pro_main
    except ImportError:
        pytest.skip("Rx_API.Rx_Pro not available (licensed submodule not installed)")

    for symbol in ("get_percentage_bents_proximal", "get_percentage_bents_distal"):
        assert hasattr(rx_pro_main, symbol), f"Rx_Pro.Rx_main.{symbol} is missing (rx_manager.py calls it)"

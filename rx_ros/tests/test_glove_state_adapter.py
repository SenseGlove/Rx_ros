"""
Adapter-correctness tests for RxManager._build_states_msg(), covering both the
public Rx_API path and the Rx_Pro path (use_Rx_Pro=True).
"""
import numpy as np

from Rx_API import Rx_main
from Rx_API import Rx_simulator as Rx_sim

from rx_ros.main.rx_manager import RxManager, FINGER_NAMES
from .testing import assert_base_glove_state_msg

# 'links_all_straight' golden pose, from rembrandt-api/Tests_Rx_API/test_kinematics.py.
_LINKS_ALL_STRAIGHT_ANGLES_RAD = [
    [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.5707963267948966],
] * 5
# Known-good abduction percentage-bents for the pose above, same source.
_LINKS_ALL_STRAIGHT_EXPECTED_ABD_PERC_BENTS = [0, 4879, 4339, 4315, 2720]
# Known-good proximal/distal percentage-bents for the same pose, from
# rembrandt-api/Rx_API/Rx_Pro/tests/test_perc_bents_distal_proximal.py.
_LINKS_ALL_STRAIGHT_EXPECTED_DISTAL_PERC_BENTS = [9613, 4542, 5163, 5550, 5613]
_LINKS_ALL_STRAIGHT_EXPECTED_PROXIMAL_PERC_BENTS = [10000, 7534, 7726, 8216, 9267]


def _set_pose(device_id, exo_angles_rad):
    device_info = Rx_main.get_device_info(device_id)
    Rx_sim.set_angles_rad(device_info, exo_angles_rad)


def test_build_state_msg_matches_live_rx_api_getters(sim_device_id, stub_rx_manager):
    _set_pose(sim_device_id, _LINKS_ALL_STRAIGHT_ANGLES_RAD)

    msg = RxManager._build_states_msg(stub_rx_manager, sim_device_id)

    assert_base_glove_state_msg(msg, sim_device_id, Rx_main, FINGER_NAMES)
    assert list(msg.percentage_bent_proximal) == []
    assert list(msg.percentage_bent_distal) == []


def test_percentage_bent_values_match_golden_table(sim_device_id, stub_rx_manager):
    """Cross-checks percentage_bents' abduction half against Rx_API's kinematics golden table."""
    _set_pose(sim_device_id, _LINKS_ALL_STRAIGHT_ANGLES_RAD)

    msg = RxManager._build_states_msg(stub_rx_manager, sim_device_id)

    np.testing.assert_allclose(
        list(msg.percentage_bents)[5:],
        _LINKS_ALL_STRAIGHT_EXPECTED_ABD_PERC_BENTS,
    )


def test_build_state_msg_matches_live_rx_pro_getters(sim_device_id_pro, stub_rx_pro_manager):
    from Rx_API.Rx_Pro import Rx_main as rx_pro_main

    _set_pose(sim_device_id_pro, _LINKS_ALL_STRAIGHT_ANGLES_RAD)

    msg = RxManager._build_states_msg(stub_rx_pro_manager, sim_device_id_pro)

    assert_base_glove_state_msg(msg, sim_device_id_pro, rx_pro_main, FINGER_NAMES)

    expected_proximal = [float(x) for x in rx_pro_main.get_percentage_bents_proximal(sim_device_id_pro)]
    np.testing.assert_allclose(list(msg.percentage_bent_proximal), expected_proximal)
    expected_distal = [float(x) for x in rx_pro_main.get_percentage_bents_distal(sim_device_id_pro)]
    np.testing.assert_allclose(list(msg.percentage_bent_distal), expected_distal)


def test_pro_percentage_bent_values_match_golden_table(sim_device_id_pro, stub_rx_pro_manager):
    """Cross-checks the abduction half and the Pro-only proximal/distal fields against their golden tables."""
    _set_pose(sim_device_id_pro, _LINKS_ALL_STRAIGHT_ANGLES_RAD)

    msg = RxManager._build_states_msg(stub_rx_pro_manager, sim_device_id_pro)

    np.testing.assert_allclose(
        list(msg.percentage_bents)[5:],
        _LINKS_ALL_STRAIGHT_EXPECTED_ABD_PERC_BENTS,
    )
    np.testing.assert_allclose(
        list(msg.percentage_bent_distal),
        _LINKS_ALL_STRAIGHT_EXPECTED_DISTAL_PERC_BENTS,
    )
    np.testing.assert_allclose(
        list(msg.percentage_bent_proximal),
        _LINKS_ALL_STRAIGHT_EXPECTED_PROXIMAL_PERC_BENTS,
    )

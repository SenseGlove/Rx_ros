"""
Shared Rx_API-adapter test support.
"""
import contextlib
import importlib.metadata

import numpy as np

from Rx_API import Rx_types as Rx_T
from Rx_API import Rx_simulator as Rx_sim
from Rx_API import Rx_callback_manager as Rx_cb
from Rx_API import Rx_timer


def get_installed_rx_api_version() -> str:
    """Installed Rx_API package version, from its setup.cfg/pyproject.toml metadata."""
    return importlib.metadata.version("Rx_API")


@contextlib.contextmanager
def sim_device(rx_main):
    """Boots one SIMULATED_GLOVE device (STEADY_MODE, filter off); tears it down on exit."""
    device_ids = rx_main.init(1, Rx_T.Config(mode=Rx_T.Mode.SIMULATED_GLOVE, simulation_mode=Rx_T.Simulation_Mode.STEADY_MODE))
    assert device_ids == [9999], (
        f"Expected rx_main.init(1, SIMULATED_GLOVE, ...) to create exactly "
        f"one device at the hard-coded id 9999 (see "
        f"Rx_main.init_rembrandt_sim), got {device_ids}. If Rx_API's "
        f"device-id allocation changed, these tests' fixed-id assumption "
        f"needs revisiting."
    )
    device_id = device_ids[0]
    rx_main.set_filter(device_id, Rx_T.Filter_type.OFF, 0.0)

    try:
        yield device_id
    finally:
        # Mirrors Rx_API's clean_state_before_test teardown ordering.
        Rx_timer.stop_timer(Rx_cb._high_freq_timer_id)
        rx_main.exit()


def assert_base_glove_state_msg(msg, device_id, rx_main, finger_names):
    """Checks RxGloveStates' non-Pro fields against live Rx_API getters."""
    assert list(msg.finger_names) == finger_names

    # joint_angles: Float64MultiArray, flattened (fingers, joints)
    expected_angles = np.array(rx_main.get_exo_angles_rad(device_id))
    assert [d.size for d in msg.joint_angles.layout.dim] == list(expected_angles.shape)
    actual_angles = np.array(msg.joint_angles.data).reshape(expected_angles.shape)
    np.testing.assert_allclose(actual_angles, expected_angles)

    # fingertip positions/orientations
    expected_pos, expected_rot = rx_main.get_fingertips_pos_rot(device_id)
    assert len(msg.finger_tip_positions) == len(expected_pos)
    for p_msg, p_expected in zip(msg.finger_tip_positions, expected_pos):
        np.testing.assert_allclose([p_msg.x, p_msg.y, p_msg.z], p_expected)
    assert len(msg.finger_tip_orientations) == len(expected_rot)
    for q_msg, q_expected in zip(msg.finger_tip_orientations, expected_rot):
        np.testing.assert_allclose([q_msg.x, q_msg.y, q_msg.z, q_msg.w], q_expected)

    # finger_distances
    expected_distances = [float(x) for x in rx_main.get_fingertip_distances(device_id)]
    np.testing.assert_allclose(list(msg.finger_distances), expected_distances)

    # finger_joint_distances
    expected_jd = np.array(rx_main.get_thumb_to_finger_joint_distances(device_id))
    assert [d.size for d in msg.finger_joint_distances.layout.dim] == list(expected_jd.shape)
    actual_jd = np.array(msg.finger_joint_distances.data).reshape(expected_jd.shape)
    np.testing.assert_allclose(actual_jd, expected_jd)

    # sensed_forces
    expected_forces = [float(x) for x in rx_main.get_forces_sensed(device_id)]
    np.testing.assert_allclose(list(msg.sensed_forces), expected_forces)

    # header.stamp: just check get_clock() produced a real, non-zero stamp.
    assert msg.header.stamp.sec > 0 or msg.header.stamp.nanosec > 0

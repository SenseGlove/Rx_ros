# SenseGlove Rx ROS
ROS 2 integration for the SenseGlove Rx haptic glove

This package is a ROS 2 wrapper around the [SenseGlove Rx Python API](https://github.com/SenseGlove/Rx_api_python) that publishes glove state data and subscribes per-finger active force feedback (A-FFB) commands. For full API reference, see the [SenseGlove API docs](https://senseglove.github.io/Rx_api_python/api-reference/).

## Initial Setup

See **[Initial Setup](docs/setup-initial.md)** for workspace setup, installing dependencies, udev rules, and WSL setup (Windows).

## Launch

```bash
# Real hardware, 1 glove (default)
ros2 launch rx_ros rx.launch.py

# Real hardware, 2 gloves
ros2 launch rx_ros rx.launch.py num_gloves:=2

# Simulation mode
ros2 launch rx_ros rx.launch.py use_simulation:=true

# Licensed Rx_Pro
ros2 launch rx_ros rx.launch.py use_Rx_Pro:=true
```
> [!NOTE]
> The rx_manager node can be run standalone as well: `ros2 run rx_ros rx_manager`

### Launch Arguments

| Argument              | Default   | Description                                                                    |
|:---                   |:---       |:---                                                                            |
| `num_gloves`          | `1`       | Number of gloves to connect                                                   |
| `use_simulation`      | `false`   | Run in simulation mode without hardware                                       |
| `use_fastcom`         | `false`   | Enable SG_FastCom shared memory so other processes (Unity/C++) can read data  |
| `use_Rx_Pro`          | `false`   | Use the licensed Rx_API.Rx_Pro API. Required for the Pro fields below         |

> [!IMPORTANT]
> Rx Pro data fields (required for retargeting) rely on [Rx_Pro_python](https://github.com/SenseGlove/Rx_pro_python_internal), a separate licensed submodule, and is not part of the open [Rx_api_python](https://github.com/SenseGlove/Rx_api_python.git) API.

## Topics

![Publisher](https://img.shields.io/badge/Publisher-/rx/glove{id}/glove_states-blue?style=flat-square)
![Type](https://img.shields.io/badge/Type-rx_msgs/RxGloveStates-orange?style=flat-square)


| Field | Type | Description |
|:---                                   |:---                           |:---                                                                                               |
| `header`                              | `std_msgs/Header`             | Timestamp                                                                                         |
| `finger_names`                        | `string[]`                    | Ordered finger labels                                                                             |
| `joint_angles`                        | `Float64MultiArray`           | Joint angles `[rad]`, shape `[fingers × joints]`                                                  |
| `finger_tip_positions`                | `geometry_msgs/Point[]`       | Fingertip positions w.r.t the finger base origin `[mm]`                                           |
| `finger_tip_orientations`             | `geometry_msgs/Quaternion[]`  | Fingertip orientations w.r.t the finger base origin                                               |
| `finger_distances`                    | `float64[]`                   | Thumb-to-`[index, middle, ring, pinky]` tip distances `[mm]                                       |
| `finger_joint_distances`              | `Float64MultiArray`           | Thumb-tip-to-`[MCP, PIP, DIP, FINGERTIP]` distances per finger `[mm]`, shape `[fingers x joints]` |
| `percentage_bents`                    | `float64[]`                   | Flexion + abduction `[0-10000]` - `[Flex (Thumb-to-Pinky), abd (Thumb-to-Pinky)]`                 |
| `percentage_bent_proximal`            | `float64[]`                   | Proximal-only flexion (clawing) `[0-10000]` - `[Thumb-to-Pinky]`. **Empty unless `use_Rx_Pro:=true`** |
| `percentage_bent_distal`              | `float64[]`                   | Distal-only flexion (clawing) `[0-10000]` - `[Thumb-to-Pinky]`. **Empty unless `use_Rx_Pro:=true`**   |
| `sensed_forces`                       | `float64[]`                   | Sensed forces for `[thumb, index, middle, ring]` `[mN]`                                           |

### Force Commands

![Subscriber](https://img.shields.io/badge/Subscriber-/rx/glove{id}/force_commands-blue?style=flat-square)
![Type](https://img.shields.io/badge/Type-rx_msgs/RxForceCommands-orange?style=flat-square)

| Field             | Type         | Description                               |
|:---               |:---          |:---                                       |
| `finger_names`    | `string[]`   | Ordered finger labels                     |
| `force_values`    | `int32[]`    | Target force per actuated finger `[thumb mN, index mN, middle mN, ring mN]`   |


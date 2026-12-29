# Release Notes

Notes for each tagged release of Rx_ros.


## v1.0.0

Initial release. Validated against Rx_API 0.9.0.

- ROS 2 wrapper around the SenseGlove Rx Python API (`Rx_API`).
- `rx_manager` node: publishes per-glove state on `/rx/glove{id}/glove_states`
  (***rx_msgs/RxGloveStates***) and subscribes to per-finger active force-feedback
  commands on `/rx/glove{id}/force_commands` (***rx_msgs/RxForceCommands***).
- Supports a simulation mode (`use_simulation:=true`), optional
  SG_FastCom shared-memory export (`use_fastcom:=true`), and optional licensed
  Rx_Pro module (`use_Rx_Pro:=true`).

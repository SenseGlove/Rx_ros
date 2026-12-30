# Initial Setup

![R2-Connection](images/R2_connection.png)

> [!NOTE]
> **Windows?** See [WSL setup](setup-wsl.md) to set up WSL2 first.

**1. Install ROS 2 & dependencies**

Follow the [ROS 2 installation guide](https://docs.ros.org/en/rolling/Releases.html) for your distro, then install:

```bash
sudo apt install -y python3-pip libxcb-cursor0
```

**2. Create workspace and Python venv**

```bash
mkdir -p ~/rx_ws/src/api
cd ~/rx_ws
python3 -m venv .venv
source ~/rx_ws/.venv/bin/activate && source /opt/ros/${ROS_DISTRO}/setup.bash
```

> [!TIP]
> Add a handy alias (run once):
>```bash
>echo "alias workonpython='source ~/rx_ws/.venv/bin/activate && source /opt/ros/\${ROS_DISTRO}/>setup.bash'" >> ~/.bashrc
>```

**3. Clone repositories**

```bash
cd ~/rx_ws/src/api
git clone https://github.com/SenseGlove/Rx_api_python.git rx_api
git clone https://github.com/SenseGlove/Rx_ros.git rx_ros
```

**4. Install Python dependencies**

```bash
pip install -r rx_ros/requirements.txt
```

**5. Install the SG API**

```bash
cd ~/rx_ws/src/api/rx_api
pip install .
```

**6. Build for ROS**

```bash
cd ~/rx_ws
colcon build --symlink-install
source install/setup.bash
```

## USB Access (udev rule)

To allow non-root USB access to the Rx glove:

```bash
echo 'SUBSYSTEM=="usb", ATTR{idVendor}=="2e8a", ATTR{idProduct}=="10f3", MODE="0666"' \
  | sudo tee /etc/udev/rules.d/99-rx-glove.rules
sudo udevadm control --reload-rules && sudo udevadm trigger
```


## Quick non-ROS test
Quick non-ROS test the glove
```bash
source ~/rx_ws/.venv/bin/activate
python ~/rx_ws/src/api/rx_api/examples/main_example.py
```

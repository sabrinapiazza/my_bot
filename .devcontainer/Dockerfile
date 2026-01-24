FROM osrf/ros:jazzy-desktop-full

# Install Foxglove, Gazebo Harmonic, and ROS2 Control for the Claw
RUN apt-get update && apt-get install -y \
    ros-jazzy-foxglove-bridge \
    ros-jazzy-ros-gz \
    ros-jazzy-ros2-control \
    ros-jazzy-ros2-controllers \
    ros-jazzy-gz-ros2-control \
    python3-colcon-common-extensions \
    git build-essential \
    && rm -rf /var/lib/apt/lists/*

RUN echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc
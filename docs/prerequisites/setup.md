---
sidebar_position: 2
---

# Prerequisites and Setup

This guide will help you set up your development environment for the Physical AI & Humanoid Robotics course.

## System Requirements

### Minimum System Requirements
- CPU: Intel i7 or AMD Ryzen 7 (8+ cores)
- RAM: 32GB DDR4
- GPU: NVIDIA RTX 3080 or equivalent (10GB+ VRAM)
- Storage: 1TB SSD
- OS: Ubuntu 22.04 LTS or Windows 10/11

### Recommended System Requirements
- CPU: Intel i9 or AMD Ryzen 9 (12+ cores)
- RAM: 64GB DDR4
- GPU: NVIDIA RTX 4090 or equivalent (24GB+ VRAM)
- Storage: 2TB NVMe SSD
- OS: Ubuntu 22.04 LTS

## Software Installation

### 1. Install Ubuntu 22.04 LTS (Recommended)

If you're using Windows, consider setting up a dual-boot system or using WSL2 (Windows Subsystem for Linux).

### 2. Install ROS 2 Humble Hawksbill

```bash
# Add the ROS 2 apt repository
sudo apt update && sudo apt install -y software-properties-common
sudo add-apt-repository universe

# Add the ROS 2 GPG key
sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg

# Add the repository to your sources list
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null

# Update and install ROS 2
sudo apt update
sudo apt install ros-humble-desktop
```

### 3. Install Gazebo Garden

```bash
# Add the Gazebo GPG key
sudo curl -sSL https://packages.osrfoundation.org/gazebo.gpg -o /usr/share/keyrings/pack-osrf-archive-keyring.gpg

# Add the repository to your sources list
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/pack-osrf-archive-keyring.gpg] http://packages.osrfoundation.org/gazebo/ubuntu-stable $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/gazebo-stable.list > /dev/null

# Update and install Gazebo
sudo apt update
sudo apt install gz-garden
```

### 4. Install Unity 2022.3 LTS

1. Go to [Unity's website](https://unity.com/)
2. Download Unity Hub
3. Install Unity 2022.3 LTS through Unity Hub
4. Install the Universal Render Pipeline (URP) package

### 5. Install NVIDIA Isaac Sim

1. Ensure you have an NVIDIA GPU with CUDA support
2. Install CUDA toolkit (version compatible with Isaac Sim)
3. Download Isaac Sim from NVIDIA Developer website
4. Follow the installation instructions for your platform

### 6. Install Python Dependencies

```bash
# Create a virtual environment
python3 -m venv ~/ai_robotics_env
source ~/ai_robotics_env/bin/activate

# Install required packages
pip install numpy scipy matplotlib jupyter
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### 7. Install Development Tools

```bash
# Install Node.js and npm (required for Docusaurus)
curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install -y nodejs

# Install Git and other tools
sudo apt install git git-lfs curl wget vim htop
```

## Verification Steps

After installation, verify that your environment is set up correctly:

### 1. Test ROS 2 Installation
```bash
source /opt/ros/humble/setup.bash
ros2 topic list
```

### 2. Test Python Environment
```bash
source ~/ai_robotics_env/bin/activate
python -c "import torch; print(f'PyTorch version: {torch.__version__}')"
```

### 3. Test Docusaurus Development Server
```bash
cd /path/to/physical-ai-bookiee/website
npm start
```

## Troubleshooting Common Issues

### Issue: CUDA Compatibility
- **Problem**: Isaac Sim requires specific CUDA versions
- **Solution**: Check Isaac Sim documentation for compatible CUDA versions

### Issue: ROS 2 Installation Failures
- **Problem**: Package dependencies not resolved
- **Solution**: Ensure your Ubuntu system is up-to-date: `sudo apt update && sudo apt upgrade`

### Issue: GPU Driver Issues
- **Problem**: Graphics-intensive applications not working
- **Solution**: Install latest NVIDIA drivers: `sudo apt install nvidia-driver-535`

## Next Steps

Once your environment is set up and verified, proceed to [Module 1: The Robotic Nervous System](../module-1/week-3/ros2-architecture.md) to begin your journey in Physical AI & Humanoid Robotics.
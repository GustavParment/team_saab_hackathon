# HIL Pipeline - Team Saab

A CI/CD pipeline for Hardware-in-the-Loop (HIL) testing of a Flappy Bird ROS simulator, built for the GitLab DevSecOps Flow Hackathon.

## Architecture

Two machines connected via Tailscale VPN (using WSL on Windows):

- **Simulator (Malin's machine)** - Runs the Flappy Bird Gazebo simulator via ROS and hosts the GitLab Runner
- **HIL Rig (Jonna's machine)** - Receives and executes safety check scripts remotely via SSH

## How it works

1. Code is pushed to GitLab
2. The GitLab Runner on the simulator machine picks up the pipeline
3. **Simulate stage** - Launches the Flappy Bird simulator (`roslaunch flappy_bird_gazebo flappy_bird.launch`)
4. **Deploy stage** - Sends `safety_check.py`, `flappy_monitor.py`, and `sensor_output.json` to the HIL rig via SSH over Tailscale
5. **Test stage** - Runs the monitoring and safety checks remotely on the HIL rig

## Pipeline stages

| Stage | What it does | Where it runs |
|-------|-------------|---------------|
| simulate | Starts the Flappy Bird ROS simulator | Malin's machine (simulator) |
| deploy | Copies scripts to the HIL rig via SSH | Malin -> Jonna via Tailscale |
| test | Runs flappy_monitor.py and safety_check.py | Jonna's machine (HIL rig) |

## Safety checks

The `safety_check.py` script reads sensor data from `sensor_output.json` and checks:
- **Tilt** must be <= 30 degrees
- **Speed** must be <= 50 cm/s

If any rule is violated, the pipeline fails.

## Network setup

Both machines run Tailscale in WSL with userspace networking:

```bash
sudo tailscaled --tun=userspace-networking &
sudo tailscale up --ssh
```

SSH between machines uses the Tailscale SOCKS5 proxy:

```bash
ssh -o ProxyCommand='nc -x localhost:1055 %h %p' jonna@100.109.1.124
```

## Prerequisites

- WSL2 on both Windows machines
- Tailscale installed in WSL
- ROS Noetic with Flappy Bird Gazebo package (simulator machine)
- GitLab Runner installed (simulator machine)
- Python 3 (HIL rig machine)

## Team

Team Saab - GitLab DevSecOps Flow Hackathon

---
title: Game Streaming with Sunshine
description: A comprehensive guide to using Sunshine for game streaming on Aurora
---

Sunshine is a self-hosted game streaming server that allows you to stream games from your Aurora desktop to any device running a Moonlight client. It offers low-latency gaming with hardware-accelerated encoding support for AMD, Intel, and NVIDIA GPUs.

## What is Sunshine?

Sunshine is an open-source, self-hosted alternative to NVIDIA GameStream that works with any GPU. It allows you to:

- Stream games from your Aurora desktop to phones, tablets, laptops, and other devices
- Play games remotely with low latency using hardware acceleration
- Access your desktop remotely for productivity tasks
- Use any Moonlight-compatible client for streaming

Sunshine is available as an optional Flatpak on Aurora and provides a web-based configuration interface for easy setup.

:::info Upgrading from the built-in version

Sunshine used to be included in the Aurora image. If you used that version, see [Moving from the Built-in Version](#moving-from-the-built-in-version).

:::

## Prerequisites

### System Requirements

**Minimum Requirements:**

- **GPU**: Hardware encoding support (see compatibility below)
- **CPU**: Intel Core i3 / AMD Ryzen 3 or higher
- **RAM**: 4GB or more
- **Network**: 5GHz 802.11ac WiFi or wired connection

**For 4K Streaming:**

- **GPU**: More recent hardware encoding support
- **CPU**: Intel Core i5 / AMD Ryzen 5 or higher
- **Network**: Wired ethernet connection recommended

### GPU Compatibility

**AMD GPUs:**

- VCE 1.0 or higher for basic streaming
- VCE 3.1 or higher recommended for 4K

**Intel GPUs:**

- VAAPI-compatible on Linux
- Skylake or newer with QuickSync for Windows compatibility
- HD Graphics 510+ for 4K

**NVIDIA GPUs:**

- NVENC-enabled cards
- GTX 1080+ for 4K on Windows
- RTX 2000 series+ for 4K on Linux

## Getting Started

### Initial Setup with ujust

Aurora provides a setup command to install and enable Sunshine:

```bash
ujust setup-sunshine
```

This command will:

- Install the Sunshine Flatpak from Flathub
- Set up the Sunshine user service and the permissions needed for virtual input devices such as gamepads
- Enable and start the Sunshine service

You will be asked to authenticate as an administrator during setup, possibly more than once.

If you installed Sunshine from Bazaar instead, run `ujust setup-sunshine enable` to finish the setup.

### Moving from the Built-in Version

If you used the version of Sunshine that was included in the Aurora image, switch to the Flatpak with:

```bash
ujust setup-sunshine enable
```

Run this at the machine itself rather than over a stream, as Sunshine is restarted and you need to authenticate.

The first time the Flatpak starts, it copies your existing settings from `~/.config/sunshine/` to its [new location](#configuration-files) and deletes the old folder. Back up the old folder first if you want to keep a copy. If you added your own applications, update their commands as described in [Adding Applications](#adding-applications).

### Flatpak Limitations

- KMS capture is not supported
- HDR streaming is not available, as Sunshine requires KMS capture for HDR on Linux

### Installing Moonlight Client

You'll need a Moonlight client on the device you want to stream to:

- **Android/iOS**: Install from app stores
- **Windows/Mac/Linux**: Download from [moonlight-stream.org](https://moonlight-stream.org)
- **Steam Deck**: Available through Discover
- **Nintendo Switch**: Available through homebrew
- **Web Browser**: Some web-based clients available

### First-Time Setup

1. **Run Aurora Setup Command** (recommended):

   ```bash
   ujust setup-sunshine
   ```

2. **Access Sunshine Web UI**:

   Open `https://localhost:47990` in your web browser, or run:

   ```bash
   ujust setup-sunshine portal
   ```

   Your browser will warn about the self-signed certificate, which is expected.

3. **Create Admin Account**:
   - On first access, you'll be prompted to create an admin username and password
   - Use a secure password as this controls access to your streaming server

4. **Configure Basic Settings**:
   - Set your desired streaming resolution and framerate
   - Configure audio settings
   - Set up client authentication

## Configuration

### Web Interface Configuration

Access the Sunshine web interface at `https://localhost:47990` to configure:

**Display Settings:**

- Output resolution (1080p, 1440p, 4K)
- Framerate (30, 60, 120 FPS)
- Bitrate settings
- HDR support (not available with the Flatpak, see [Flatpak Limitations](#flatpak-limitations))

**Audio Settings:**

- Audio device selection
- Surround sound configuration
- Audio codec preferences

**Input Settings:**

- Gamepad support
- Keyboard and mouse input
- Touch input handling

**Network Settings:**

- Port configuration (default 47989-47990)
- UPnP settings
- External IP configuration

### Adding Applications

1. **Navigate to Applications** in the web UI
2. **Add New Application**:
   - **Name**: Display name for the app
   - **Command**: Full path to executable
   - **Working Directory**: Application folder
   - **Image Path**: Optional icon for the app

The Flatpak runs in a sandbox, so commands that run on your system must start with `flatpak-spawn --host`.

**Example Game Configuration:**

```
Name: Steam Big Picture
Command: flatpak-spawn --host flatpak run com.valvesoftware.Steam steam://open/bigpicture
Working Directory: /home/YourUserName
```

**Example Desktop Configuration:**

```
Name: Desktop
Command: (leave empty)
```

### Firewall Configuration

`ujust setup-sunshine` does not change your firewall. If clients cannot connect, make sure these ports are open:

```bash
# Allow Sunshine through firewall
sudo firewall-cmd --permanent --add-port=47984/tcp
sudo firewall-cmd --permanent --add-port=47989/tcp
sudo firewall-cmd --permanent --add-port=47990/tcp
sudo firewall-cmd --permanent --add-port=48010/tcp
sudo firewall-cmd --permanent --add-port=47998-48000/udp
sudo firewall-cmd --reload
```

For systems using UFW:

```bash
sudo ufw allow 47984/tcp
sudo ufw allow 47989/tcp
sudo ufw allow 47990/tcp
sudo ufw allow 48010/tcp
sudo ufw allow 47998:48000/udp
```

## Client Setup and Pairing

### Pairing a New Device

1. **Start Sunshine**: Ensure Sunshine is running on Aurora
2. **Add Host in Moonlight**:
   - Open Moonlight on your client device
   - Add host using your Aurora IP address
   - Select the host, and Moonlight will show a pairing PIN
3. **Enter the PIN in Sunshine**:
   - Access the web UI at `https://localhost:47990`
   - Go to the "PIN" section and enter the PIN shown by Moonlight

### Finding Your IP Address

```bash
# Find your local IP address
ip addr show | grep 'inet ' | grep -v '127.0.0.1'
# Or use the simpler command:
hostname -I
```

## Optimizing Performance

### Network Optimization

**For Best Performance:**

- Use wired ethernet connection when possible
- Ensure strong WiFi signal (5GHz preferred)
- Consider gaming routers with QoS features
- Minimize network traffic during streaming

**Bitrate Guidelines:**

- **1080p 60fps**: 10-20 Mbps
- **1440p 60fps**: 20-40 Mbps
- **4K 60fps**: 50-100 Mbps

### Hardware Acceleration

Sunshine automatically detects and uses available hardware encoders:

**Check Hardware Encoding Status:**

- Monitor the Sunshine logs for encoder information
- NVENC (NVIDIA), QuickSync (Intel), or VCE (AMD) should be detected
- Software encoding will be used as fallback

**GPU Settings for NVIDIA:**

```bash
# Ensure NVIDIA drivers are properly installed
nvidia-smi
# Check for NVENC support
nvidia-ml-py3
```

### Gaming-Specific Optimizations

**Steam Configuration:**

- Enable Hardware Accelerated GPU Scheduling in Windows (if dual-booting)
- Use Steam Big Picture mode for controller support
- Configure Steam In-Home Streaming settings

**Reduce Input Lag:**

- Use "Fast" encoding preset
- Lower framerate cap if needed
- Enable "Reduce Buffering" in Moonlight client
- Use wired controllers when possible

## Managing Sunshine

### Sunshine Service Control

For initial setup:

```bash
# Install Sunshine and enable the service
ujust setup-sunshine enable

# Disable the service
ujust setup-sunshine disable

# Disable the service and uninstall Sunshine, keeping your settings
ujust setup-sunshine uninstall
```

For manual service management:

```bash
# Check Sunshine status
systemctl --user status app-dev.lizardbyte.app.Sunshine.service

# Start Sunshine
systemctl --user start app-dev.lizardbyte.app.Sunshine.service

# Stop Sunshine
systemctl --user stop app-dev.lizardbyte.app.Sunshine.service

# Enable automatic startup
systemctl --user enable app-dev.lizardbyte.app.Sunshine.service

# Disable automatic startup
systemctl --user disable app-dev.lizardbyte.app.Sunshine.service
```

### Configuration Files

Sunshine configuration is stored in:

```
~/.var/app/dev.lizardbyte.app.Sunshine/config/sunshine/
├── sunshine.conf       # Main configuration
├── apps.json           # Application definitions
├── sunshine_state.json # Web UI login and paired devices
└── credentials/        # Certificates
```

### Viewing Logs

```bash
# View real-time logs
journalctl --user -f -u app-dev.lizardbyte.app.Sunshine.service

# View recent logs
journalctl --user -u app-dev.lizardbyte.app.Sunshine.service --since "1 hour ago"
```

## Troubleshooting

### Common Issues

**Cannot Connect to Web UI:**

- Verify Sunshine is running: `systemctl --user status app-dev.lizardbyte.app.Sunshine.service`
- Check firewall settings
- Make sure the address starts with `https://`, as plain `http://` does not work

**Client Cannot Find Host:**

- Verify Aurora IP address
- Check firewall configuration
- Ensure both devices are on same network
- Try manual IP entry in Moonlight

**Poor Streaming Quality:**

- Check network bandwidth and latency
- Reduce resolution or framerate
- Adjust bitrate settings
- Verify hardware encoding is working

**Audio Issues:**

- Check audio device selection in Sunshine
- Verify audio is working on Aurora host
- Test different audio codecs
- Check client device audio settings

**Controller Not Working:**

- Verify controller works on Aurora host
- Check input settings in Sunshine
- Try different controller mapping
- Ensure gamepad support is enabled

### Performance Issues

**High Latency:**

- Use wired connection
- Reduce encoding settings
- Close unnecessary applications
- Check for network interference

**Stuttering or Lag:**

- Monitor CPU/GPU usage during streaming
- Adjust encoder settings
- Check for thermal throttling
- Verify sufficient network bandwidth

**Black Screen Issues:**

- Try different display capture method
- Check GPU driver status
- Verify application compatibility
- Test with desktop streaming first

### Getting Help

**Log Collection:**

```bash
# Collect detailed logs for troubleshooting
journalctl --user -u app-dev.lizardbyte.app.Sunshine.service > sunshine_logs.txt
```

**Community Support:**

- [LizardByte Discord](https://discord.gg/A7MXQKM)
- [Sunshine GitHub Issues](https://github.com/LizardByte/Sunshine/issues)
- [Aurora Community Forums](https://universal-blue.discourse.group/)

## Advanced Usage

### Custom Applications

**Adding Non-Steam Games:**

```json
{
  "name": "Custom Game",
  "cmd": "flatpak-spawn --host /path/to/game/executable",
  "working-dir": "/path/to/game/",
  "image-path": "/path/to/icon.png"
}
```

**Desktop Environments:**

- Stream entire desktop for productivity use
- Configure multiple desktop environments
- Set up virtual displays for dedicated streaming

### Remote Access

Sunshine isn't just for gaming - it can provide full remote desktop access:

**Desktop Streaming:**

- Add KDE Plasma as an application
- Stream productivity applications
- Access files and settings remotely

**Security Considerations:**

- Use strong authentication
- Consider VPN for external access
- Regularly update Sunshine
- Monitor access logs

### Multiple GPU Setups

For systems with multiple GPUs:

- Configure which GPU handles encoding
- Set up GPU-specific profiles
- Monitor GPU usage during streaming

## Best Practices

### Security

- **Use Strong Passwords**: For both Aurora user account and Sunshine admin
- **Network Isolation**: Consider separate network for streaming if needed
- **Regular Updates**: Sunshine is updated along with your other Flatpaks. Run `ujust setup-sunshine enable` after an update to refresh its device permissions
- **Access Control**: Monitor which devices are paired

### Performance

- **Dedicated Streaming Setup**: Consider dedicated GPU for encoding if available
- **Network Infrastructure**: Invest in quality network equipment
- **System Maintenance**: Keep Aurora updated and optimized
- **Monitor Resources**: Watch CPU/GPU usage during streaming

### User Experience

- **Test Configurations**: Try different settings for optimal experience
- **Multiple Profiles**: Set up different quality profiles for different devices
- **Controller Setup**: Ensure controllers work well on target devices
- **Backup Configuration**: Save working configurations

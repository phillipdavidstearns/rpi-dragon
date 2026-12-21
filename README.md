# rpi-dragon



## Installation

1. `$ sudo apt-get update && sudo apt-get install git portaudio19-dev python3-dev`
1. `$ git clone https://github.com/phillipdavidstearns/rpi-dragon.git`
1. `$ sudo python3 -m pip install -e ./rpi-dragon`

## Usage

```python
from rpi_dragon import Dragon

# setup
dragon = Dragon(
  interfaces = ['eth0','wlan0'], # specify network devices by name,
  chunk_size = 2048, # sets the number of bytes for print/audio output buffer
  print_enabled = False, # enables/disables printing of data to the console
  color_enabled = False, # enables/disables colorizing of characters
  linebreak_enabled = False, # enables/disables printing of line break characters
  audio_device_index = 0, # sets the audio output device
  sample_rate = 48000, # audio sampling rate
  sample_width = 1, # width * 8 = bit depth
  log_aps = True, # enables/disables loggin access points from probe requests
  audio_only = False, # completely disables console output
  qty_channels = None, # set only to establish the max number of interfaces to audify
  socket_poll_rate = 0.0001, #seconds between polling of socket for new data]
  writer_poll_rate = 0.001 #seconds between writing text to screen
)

dragon.start()

# It's recommended to create a wait loop to allow Dragon to finish starting up
while not dragon.isReady:
  logging.warning('Dragon Not Ready Yet!')
  time.sleep(1)

print(f"dragon.get_writer_state(): {repr(dragon.get_writer_state)}")

dragon.stop()
```

###  `interfaces`

Sets which interface names to use when setting up sockets to listen on. Requires a `list` of `str` types or and empty `list`

Note: If `qty_channels` is not set, the number of interfaces supplied (max 2). If no interfaces are supplied and `qty_channels` is not set, the Dragon object defaults to 1-channel output and has no socket `Listener` set up. The method `.set_socket_interface(<channel_index>, <iface_name>)` can be called on a running `Dragon` instance to set the `Listener` `interface` for a the specified channel index (left (mono) = 0, right = 1).

### `chunk_size`

Sets the number of bytes for print/audio output buffers. If too small, audio output will stutter when the buffers become backlogged. If too large, there will be a significant delay and choppiness. This can be adjusted for your device and application.

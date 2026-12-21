from rpi_dragon import Dragon
from time import sleep
import logging
import sys, traceback
  
if __name__ == '__main__':

  dragon= None

  logging.basicConfig(
    level=10,
    format='[rpi_dragon test] - %(levelname)s | %(message)s'
  )

  try:

    logging.debug("Initializing Dragon.")

    dragon = Dragon(
      interfaces = [], # specify network devices by name,
      chunk_size = 2048, # sets the number of bytes for print/audio output buffer
      print_enabled = True, # enables/disables printing of data to the console
      color_enabled = True, # enables/disables colorizing of characters
      linebreak_enabled = True, # enables/disables printing of line break characters
      audio_device_index = 0, # sets the audio output device
      sample_rate = 48000, # audio sampling rate
      sample_width = 1, # width * 8 = bit depth
      log_aps = False, # enables/disables loggin access points from probe requests
      audio_only = False, # completely disables console output
      qty_channels = 1, # set only to establish the max number of interfaces to audify
      socket_poll_rate = 0.0001, #seconds between polling of socket for new data]
      writer_poll_rate = 0.001 #seconds between writing text to screen
    )

    logging.debug("Starting Dragon.")
    dragon.start()

    while not dragon.isReady:
      logging.warning('Dragon Not Ready Yet!')
      sleep(1)

    dragon.set_socket_interface(0, 'wlan0')
    
    logging.debug("Running for 10 seconds.")
    sleep(10)

    dragon.stop()

  except Exception as e:
    logging.error(f"Something went wrong: {repr(e)}")
    print("-"*60)
    traceback.print_exc(file=sys.stdout)
    print("-"*60)
  finally:
    if dragon: dragon.stop()
    exit()

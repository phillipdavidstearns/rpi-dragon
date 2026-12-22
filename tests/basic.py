from rpi_dragon import Dragon
from time import sleep
import logging
import sys, traceback
from signal import *

def shutdown():
  if dragon: dragon.stop()
  exit()

def SIGINT_handler(sig, frame):
  print('\nSIGINT received!')
  shutdown()

# catch termination signals from the system
def SIGTERM_handler(sig, frame):
  print('\nSIGTERM received!')
  shutdown()
  
if __name__ == '__main__':

  dragon = None

  # interrupt and terminate signal handling
  signal(SIGINT, SIGINT_handler)
  signal(SIGTERM, SIGTERM_handler)

  logging.basicConfig(
    level=10,
    format='[rpi_dragon test] - %(levelname)s | %(message)s'
  )

  try:

    logging.debug("Initializing Dragon.")

    dragon = Dragon(
      interfaces = ['wlan0', 'eth0'], # specify network devices by name,
      chunk_size = 2048, # sets the number of bytes for print/audio output buffer
      print_enabled = True, # enables/disables printing of data to the console
      color_enabled = True, # enables/disables colorizing of characters
      linebreak_enabled = True, # enables/disables printing of line break characters
      audio_device_index = 0, # sets the audio output device
      sample_rate = 48000, # audio sampling rate
      sample_width = 1, # width * 8 = bit depth
      log_aps = False, # enables/disables loggin access points from probe requests
      audio_only = False, # completely disables console output
    )

    logging.debug("Starting Dragon.")
    dragon.start()

    while True:
      sleep(1)

  except Exception as e:
    logging.error(f"Something went wrong: {repr(e)}")
  finally:
    shutdown()

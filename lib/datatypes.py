"""
lib/datatypes.py

Custom datatype definitions
"""

import os
import sys
import subprocess
import configparser
from . import daemons
from . import exceptions

class LighttpdConfigurationFileHandler(object):
    """ Contains methods for dynamically generating the configuration
    file for hostapd
    """

    def __init__(self, config=None, logger=None):
        """ Initialize the object
        """
        # Store arguments locally
        self.config = config
        self.logger = logger

        # Create the directory for the lighttpd configuration file if it does not already exist
        if not os.path.isdir(os.path.split(self.config["WEBSERVER"]["lighttpd_config_file"])[0]):
            os.makedirs(os.path.split(self.config["WEBSERVER"]["lighttpd_config_file"])[0])

    def generate_lighttpd_config_file(self):
        """ Dynamically generate the lighttpd configuration file
        """

        # Initialize a list to hold configuration file settings
        settings = []

        # Generate the base settings
        for setting in [

        ]:
            settings.append(setting)

class WebServer(object):
    """ Web server
    """

    def __init__(self, config=None, logger=None):
        """ Initialize the object
        """
        self.config = config
        self.logger = logger
        self.state = "not running"

    def start(self):
        """ Start the web server
        """
        pass

    def stop(self):
        """ Stop the web server
        """
        pass

    def restart(self):
        """ Restart the web server
        """
        pass

    def configure(self, setting, value):
        """ Change the value of a configuration setting
        """
        pass

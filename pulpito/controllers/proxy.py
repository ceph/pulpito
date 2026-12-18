from pecan import conf, expose
import requests
from urllib.parse import urljoin


PADDLES_REQUEST_TIMEOUT = 60


class ProxyController(object):
    """
    Allows the client to indirectly query a paddles instance. Useful if paddles
    lives behind a firewall, but pulpito does not.
    """
    def __init__(self, query):
        self.query = query
        self.base_url = conf.paddles_address

    @expose('json')
    def branches(self):
        url = urljoin(self.base_url, '/runs/branch/')
        resp = requests.get(url, timeout=PADDLES_REQUEST_TIMEOUT)
        resp.raise_for_status()
        return resp.json()

    @expose('json')
    def machine_types(self):
        url = urljoin(self.base_url, '/nodes/machine_types/')
        resp = requests.get(url, timeout=PADDLES_REQUEST_TIMEOUT)
        resp.raise_for_status()
        return resp.json()

    @expose('json')
    def suites(self):
        url = urljoin(self.base_url, '/runs/suite/')
        resp = requests.get(url, timeout=PADDLES_REQUEST_TIMEOUT)
        resp.raise_for_status()
        return resp.json()

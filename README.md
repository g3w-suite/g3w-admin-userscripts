# G3W-ADMIN-USERSCRIPTS

[![PyPI version](https://img.shields.io/pypi/v/g3w-admin-userscripts)](https://pypi.org/project/g3w-admin-userscripts/)

Easily inject custom JS, CSS and HTML snippets into your WebGIS.


![image](https://github.com/user-attachments/assets/63890c04-c606-447c-9973-9a78a7af4f00)

![image](https://github.com/user-attachments/assets/4a6a6d11-633e-40a7-9be6-eb741b652a29)

## Installation

Install it from PyPI:

```sh
pip install g3w-admin-userscripts
```

Add `userscripts` to `G3WADMIN_LOCAL_MORE_APPS` in `local_settings.py`:

```python
G3WADMIN_LOCAL_MORE_APPS = [
    ...
    'userscripts',
    ...
]
```

Run `manage.py collectstatic` and `manage.py sitetree_resync_apps userscripts`.


## CI/CD

- [ci.yml](.github/workflows/ci.yml) runs checks and Docker tests.
- [cd.yml](.github/workflows/cd.yml) publishes to PyPI and creates a GitHub release.

**Compatibile with:**
[![g3w-admin version](https://img.shields.io/badge/g3w--admin-4.0-1EB300.svg?style=flat)](https://github.com/g3w-suite/g3w-admin/tree/v.4.0.x)
[![g3w-suite-docker version](https://img.shields.io/badge/g3w--suite--docker-4.0-1EB300.svg?style=flat)](https://github.com/g3w-suite/g3w-suite-docker/tree/v4.0.x)

---

**License:** MPL-2
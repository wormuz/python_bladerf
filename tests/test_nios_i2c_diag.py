import os
import subprocess
import sys

import pytest

from python_bladerf.pylibbladerf.pybladerf import (
    PYBLADERF_ERR_INVAL,
    PyBladerfDevice,
)


def test_unopened_device_reaches_native_null_check():
    with pytest.raises(PYBLADERF_ERR_INVAL):
        PyBladerfDevice().pybladerf_get_nios_i2c_diag()


def test_fpga_image_path_unopened_device_reaches_native_null_check():
    with pytest.raises(PYBLADERF_ERR_INVAL):
        PyBladerfDevice().pybladerf_get_fpga_image_path()


def test_uart_drops_requires_open_device():
    with pytest.raises(PYBLADERF_ERR_INVAL):
        PyBladerfDevice().pybladerf_get_nios_uart_drops()


@pytest.mark.parametrize('status, expected', [(0, '4000000000'), (-8, 'PYBLADERF_ERR_UNSUPPORTED')])
def test_uart_drops_value_and_missing_counter(tmp_path, status, expected):
    # A preloaded stand-in for the native call: no device is opened.
    (tmp_path / 'stub.c').write_text(
        '#include <stdint.h>\n'
        'int bladerf_get_nios_uart_drops(void *dev, uint32_t *count)\n'
        f'{{ (void)dev; *count = 4000000000u; return {status}; }}\n')
    stub = tmp_path / 'stub.so'
    subprocess.run(['cc', '-shared', '-fPIC', str(tmp_path / 'stub.c'), '-o', str(stub)], check=True)
    code = (
        'from python_bladerf.pylibbladerf.pybladerf import PyBladerfDevice\n'
        'try:\n'
        '    print(PyBladerfDevice().pybladerf_get_nios_uart_drops())\n'
        'except Exception as error:\n'
        '    print(type(error).__name__)\n')
    result = subprocess.run([sys.executable, '-c', code], env={**os.environ, 'LD_PRELOAD': str(stub)},
                            capture_output=True, text=True, check=True)
    assert result.stdout.strip() == expected
